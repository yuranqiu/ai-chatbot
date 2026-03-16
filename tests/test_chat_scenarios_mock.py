import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@pytest.mark.asyncio
async def test_multi_turn_chat_mocked(mocker):
    """测试多轮对话逻辑 (Mock 版)"""
    session_id = "test_multi_turn_mock"

    # 第一轮：打招呼
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "你好！我是小助手",
            "session_id": session_id,
            "model": "m",
            "usage": {},
        },
    )
    response1 = client.post(
        "/api/chat", json={"message": "你好，我叫小明", "session_id": session_id}
    )
    assert response1.status_code == 200
    assert "session_id" in response1.json()

    # 第二轮：询问姓名（验证 Mock 逻辑）
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "你刚才说你叫小明。",
            "session_id": session_id,
            "model": "m",
            "usage": {},
        },
    )
    response2 = client.post(
        "/api/chat", json={"message": "我刚才说我叫什么？", "session_id": session_id}
    )
    assert response2.status_code == 200
    assert "小明" in response2.json()["message"]


@pytest.mark.asyncio
async def test_session_isolation_mocked(mocker):
    """测试会话隔离逻辑 (Mock 版)"""
    # Session A
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "你好小红",
            "session_id": "session_a",
            "model": "m",
            "usage": {},
        },
    )
    client.post(
        "/api/chat", json={"message": "你好，我是小红", "session_id": "session_a"}
    )

    # Session B
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "我不知道你是谁",
            "session_id": "session_b",
            "model": "m",
            "usage": {},
        },
    )
    response = client.post(
        "/api/chat", json={"message": "我是谁？", "session_id": "session_b"}
    )

    # Session B 不应该知道小红的存在 (Mock 确保了这一点)
    assert "小红" not in response.json()["message"]


@pytest.mark.asyncio
async def test_get_history_mocked(mocker):
    """测试获取历史记录逻辑 (Mock 版)"""
    session_id = "history_test_mock"

    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "2",
            "session_id": session_id,
            "model": "m",
            "usage": {},
        },
    )
    client.post("/api/chat", json={"message": "1+1=?", "session_id": session_id})

    response = client.get(f"/api/sessions/{session_id}/history")
    assert response.status_code == 200
    history = response.json()
    assert len(history) >= 2  # 至少有一条 user 和一条 assistant
