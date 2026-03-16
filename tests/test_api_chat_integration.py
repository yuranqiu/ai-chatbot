import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@pytest.mark.skip(reason="需要真实的 OpenAI API Key，建议手动运行")
def test_multi_turn_chat_integration():
    """多轮对话集成测试 (需要真实环境)"""
    session_id = "test_session_123"

    # 第一轮：打招呼
    response1 = client.post(
        "/api/chat", json={"message": "你好，我叫小明", "session_id": session_id}
    )
    assert response1.status_code == 200
    assert "session_id" in response1.json()

    # 第二轮：询问姓名（验证上下文）
    response2 = client.post(
        "/api/chat", json={"message": "我刚才说我叫什么？", "session_id": session_id}
    )
    assert response2.status_code == 200
    # 验证回复中包含 "小明"
    assert "小明" in response2.json()["message"]


@pytest.mark.skip(reason="需要真实的 OpenAI API Key")
def test_session_isolation_integration():
    """会话隔离集成测试"""
    # Session A 说自己是小红
    client.post(
        "/api/chat", json={"message": "你好，我是小红", "session_id": "session_a"}
    )

    # Session B 问我是谁
    response = client.post(
        "/api/chat", json={"message": "我是谁？", "session_id": "session_b"}
    )

    # Session B 不应该知道小红的存在
    assert "小红" not in response.json()["message"]


@pytest.mark.skip(reason="需要真实的 OpenAI API Key")
def test_get_history_integration():
    """测试获取历史记录集成逻辑"""
    session_id = "history_test"
    client.post("/api/chat", json={"message": "1+1=?", "session_id": session_id})

    response = client.get(f"/api/sessions/{session_id}/history")
    assert response.status_code == 200
    history = response.json()
    assert len(history) >= 2  # 至少有一条 user 和一条 assistant
