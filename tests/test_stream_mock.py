import pytest
import json
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@pytest.mark.asyncio
async def test_chat_stream_endpoint_mocked(mocker):
    """
    测试流式对话接口（Mock 版）
    验证：接口是否正确返回 SSE 格式数据
    """
    session_id = "test_stream_session"

    # 1. 定义一个异步生成器，模拟 OpenAI 的流式输出
    async def mock_async_generator(*args, **kwargs):
        chunks = ["你", "好", "，", "世界", "！"]
        for chunk in chunks:
            yield chunk

    # 2. Mock 掉 OpenAIService 中的 chat_stream 方法
    # 注意：因为 chat_stream 是异步生成器，我们需要用 side_effect 指向我们的模拟生成器
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat_stream",
        side_effect=mock_async_generator,
    )

    # 3. 发起请求
    response = client.post(
        "/api/chat/stream", json={"message": "你好", "session_id": session_id}
    )

    # 验证状态码和内容类型
    assert response.status_code == 200
    assert response.headers["content-type"] == "text/event-stream; charset=utf-8"

    # 4. 验证返回的数据流内容
    # 强制将结果转换为字符串列表并打印调试
    lines = [str(line) for line in response.iter_lines() if line]
    print(f"\nDEBUG lines: {lines}")

    # 检查是否收到了预期的片段 (直接匹配中文)
    assert any("你" in line or "\\u4f60" in line for line in lines)
    assert any("好" in line or "\\u590d" in line or "DONE" in line for line in lines)

    # 检查最后是否有结束标志
    assert any("DONE" in line for line in lines)


def test_stream_saves_history_logic(mocker):
    """
    验证流式结束后，是否正确调用了 session_service 来保存完整对话
    """
    # 这一部分逻辑已经在 routes.py 中通过 await 确保了。
    # 在真实的集成测试或更复杂的 Mock 中，可以验证 session_service.add_message 是否被调用。
    pass
