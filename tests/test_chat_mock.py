import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.openai_service import OpenAIService

client = TestClient(app)


@pytest.mark.asyncio
async def test_chat_endpoint_mocked(mocker):
    # 1. 定义一个“假”的返回结果，模拟 OpenAIService.chat 的返回格式
    mock_response = {
        "message": "你好！我是被 Mock 的 AI 助手。",
        "session_id": "test_session",
        "model": "mock-model",
        "usage": {"total_tokens": 10, "prompt_tokens": 5, "completion_tokens": 5},
    }

    # 2. 使用 mocker “劫持” OpenAIService 中的 chat 方法
    # 注意：路径要写完整，指向被调用的类方法
    mock_chat = mocker.patch(
        "app.services.openai_service.OpenAIService.chat", return_value=mock_response
    )

    # 3. 发起真实的 HTTP 请求
    response = client.post(
        "/api/chat", json={"message": "你是谁？", "session_id": "test_session"}
    )

    # 4. 验证结果
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "你好！我是被 Mock 的 AI 助手。"
    assert data["model"] == "mock-model"

    # 5. 验证 mock 方法是否真的被调用了
    mock_chat.assert_called_once()

    print("\nDEBUG: Mock 测试成功，未产生真实 API 调用。")


def test_multi_turn_mocked(mocker):
    """
    测试多轮对话逻辑（Mock 版）
    即使不联网，也能验证 session_service 是否正确存取了历史
    """
    session_id = "mock_multi_turn"

    # 模拟第一次返回
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        side_effect=[
            {
                "message": "第一轮回复",
                "session_id": session_id,
                "model": "m",
                "usage": {},
            },
            {
                "message": "第二轮回复",
                "session_id": session_id,
                "model": "m",
                "usage": {},
            },
        ],
    )

    # 发送第一条
    client.post("/api/chat", json={"message": "1", "session_id": session_id})

    # 获取历史，验证是否存进去了
    history_res = client.get(f"/api/sessions/{session_id}/history")
    assert len(history_res.json()) == 2  # 1 user + 1 assistant
