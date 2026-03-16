import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    """测试根路径欢迎信息"""
    response = client.get("/api/")
    assert response.status_code == 200
    assert "version" in response.json()


def test_health_check():
    """测试健康检查接口"""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_system_info():
    """测试系统信息接口"""
    response = client.get("/api/info")
    assert response.status_code == 200
    assert "platform" in response.json()


def test_get_roles():
    """测试获取内置角色列表"""
    response = client.get("/api/prompts/roles")
    assert response.status_code == 200
    roles = response.json()
    assert isinstance(roles, list)
    assert any(r["role"] == "coder" for r in roles)


def test_get_templates():
    """测试获取提示词模板列表"""
    response = client.get("/api/prompts/templates")
    assert response.status_code == 200
    templates = response.json()
    assert "explain" in templates


@pytest.mark.asyncio
async def test_session_management(mocker):
    """测试会话管理逻辑 (列表、删除) - 使用 Mock 避免真实 API 调用"""
    session_id = "test_session_management"

    # Mock OpenAI 响应
    mocker.patch(
        "app.services.openai_service.OpenAIService.chat",
        return_value={
            "message": "hi",
            "session_id": session_id,
            "model": "m",
            "usage": {},
        },
    )

    # 先产生一条记录
    client.post("/api/chat", json={"message": "hi", "session_id": session_id})

    # 列出所有会话
    sessions_res = client.get("/api/sessions")
    assert session_id in sessions_res.json()

    # 删除会话
    del_res = client.get(f"/api/sessions/{session_id}/history")
    assert del_res.status_code == 200

    client.delete(f"/api/sessions/{session_id}")
    sessions_res_after = client.get("/api/sessions")
    assert session_id not in sessions_res_after.json()
