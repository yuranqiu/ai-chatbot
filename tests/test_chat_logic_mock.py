import pytest
import json
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@pytest.mark.asyncio
async def test_standard_chat_mocked(mocker):
    """测试标准对话流程 (Mock OpenAI)"""
    session_id = "mock_chat_session"
    mock_response = {
        "message": "Hello, I am a mock assistant.",
        "session_id": session_id,
        "model": "gpt-3.5-turbo",
        "usage": {"total_tokens": 10},
    }

    mock_chat = mocker.patch(
        "app.services.openai_service.OpenAIService.chat", return_value=mock_response
    )

    response = client.post(
        "/api/chat", json={"message": "Who are you?", "session_id": session_id}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Hello, I am a mock assistant."
    mock_chat.assert_called_once()


@pytest.mark.asyncio
async def test_stream_chat_mocked(mocker):
    """测试流式对话逻辑 (Mock AsyncStream)"""
    session_id = "mock_stream_session"

    async def mock_async_generator(*args, **kwargs):
        for chunk in ["Hi", " ", "there", "!"]:
            yield chunk

    mocker.patch(
        "app.services.openai_service.OpenAIService.chat_stream",
        side_effect=mock_async_generator,
    )

    response = client.post(
        "/api/chat/stream", json={"message": "Say hi", "session_id": session_id}
    )

    assert response.status_code == 200
    assert response.headers["content-type"] == "text/event-stream; charset=utf-8"

    # 逐行读取流数据
    lines = [line for line in response.iter_lines() if line]
    assert any("Hi" in line for line in lines)
    assert any("there" in line for line in lines)
    assert any("DONE" in line for line in lines)


@pytest.mark.asyncio
async def test_chat_with_prompt_template_mocked(mocker):
    """测试带模板的对话逻辑 (Mock)"""
    session_id = "mock_prompt_session"

    mock_response = {
        "message": "Quantum mechanics is...",
        "session_id": session_id,
        "model": "gpt-3.5-turbo",
        "usage": {"total_tokens": 50},
    }
    mock_chat = mocker.patch(
        "app.services.openai_service.OpenAIService.chat", return_value=mock_response
    )

    payload = {
        "request": {
            "message": "ignore me",
            "session_id": session_id,
            "role": "teacher",
        },
        "template_args": {"topic": "Quantum Physics"},
    }

    response = client.post("/api/chat/with-prompt?template_id=explain", json=payload)

    assert response.status_code == 200
    args, _ = mock_chat.call_args
    called_request = args[0]
    # 验证模板是否正确渲染
    assert "解释" in called_request.message  # 匹配中文模板中的“解释一下”
    assert "quantum physics" in called_request.message.lower()


@pytest.mark.asyncio
async def test_multi_turn_history_logic_mocked(mocker):
    """测试多轮对话时历史记录的传递 (Mock)"""
    from app.services.session_service import session_service

    session_id = "mock_multi_turn"
    # 清理会话，确保测试隔离
    session_service.delete_session(session_id)

    # 第一次对话
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "R1",
            "session_id": session_id,
            "model": "m",
            "usage": {},
        },
    )
    client.post("/api/chat", json={"message": "Q1", "session_id": session_id})

    # 第二次对话
    mock_chat = mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "R2",
            "session_id": session_id,
            "model": "m",
            "usage": {},
        },
    )
    client.post("/api/chat", json={"message": "Q2", "session_id": session_id})

    # 验证第二次调用时，history 是否包含了第一轮
    args, _ = mock_chat.call_args
    history = args[0].history
    assert len(history) == 2  # 1 user + 1 assistant
    assert history[0]["content"] == "Q1"
    assert history[1]["content"] == "R1"
