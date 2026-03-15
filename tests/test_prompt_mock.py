import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_roles_endpoint():
    """测试获取角色列表接口"""
    response = client.get("/api/prompts/roles")
    assert response.status_code == 200
    roles = response.json()
    # 验证是否包含预设的角色
    role_names = [r["role"] for r in roles]
    assert "coder" in role_names
    assert "teacher" in role_names

def test_get_templates_endpoint():
    """测试获取模板列表接口"""
    response = client.get("/api/prompts/templates")
    assert response.status_code == 200
    templates = response.json()
    assert "explain" in templates
    assert "summarize" in templates

def test_chat_with_prompt_logic_mocked(mocker):
    """
    测试带模板的对话逻辑（Mock 掉 OpenAI 调用）
    验证：当使用 template_id=explain 时，message 是否被正确替换
    """
    session_id = "test_prompt_session"
    
    # 1. Mock 掉 OpenAI 的 chat 方法，直接返回一个固定结果
    mock_response = {
        "message": "量子力学是研究微观粒子的物理学分支...",
        "session_id": session_id,
        "model": "gpt-3.5-turbo",
        "usage": {"total_tokens": 50},
    }
    mock_chat = mocker.patch(
        "app.services.openai_service.OpenAIService.chat", 
        return_value=mock_response
    )

    # 2. 准备请求数据
    payload = {
        "request": {
            "message": "随便填", # 应该被模板覆盖
            "session_id": session_id,
            "role": "teacher"
        },
        "template_args": {
            "topic": "量子力学"
        }
    }

    # 3. 发送请求
    response = client.post("/api/chat/with-prompt?template_id=explain", json=payload)

    # 4. 验证结果
    assert response.status_code == 200
    data = response.json()
    assert "量子力学" in data["message"]

    # 5. 【关键点】验证 OpenAI 接收到的参数
    # 检查 mock_chat 被调用时，request.message 是否被替换成了模板格式化后的内容
    args, kwargs = mock_chat.call_args
    called_request = args[0]
    # 验证模板是否生效：应匹配 "请用通俗易懂的语言向我解释一下什么是 量子力学。"
    assert "解释一下什么是 量子力学" in called_request.message