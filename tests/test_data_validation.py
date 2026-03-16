import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_missing_required_field():
    """测试缺失必填字段 (message)"""
    # 故意不传 message
    response = client.post("/api/chat", json={"session_id": "test"})
    assert response.status_code == 422
    data = response.json()
    # 验证报错信息中包含 message 字段缺失的提示
    assert data["detail"][0]["loc"] == ["body", "message"]
    assert data["detail"][0]["type"] == "missing"


def test_message_too_long():
    """测试消息长度超过限制 (max_length=2000)"""
    long_message = "a" * 2001
    response = client.post("/api/chat", json={"message": long_message})
    assert response.status_code == 422
    data = response.json()
    assert "string_too_long" in data["detail"][0]["type"]


def test_temperature_out_of_range():
    """测试 temperature 超出范围 (0-2.0)"""
    # 测试大于 2.0
    response = client.post("/api/chat", json={"message": "hi", "temperature": 2.5})
    assert response.status_code == 422

    # 测试小于 0
    response = client.post("/api/chat", json={"message": "hi", "temperature": -0.5})
    assert response.status_code == 422


def test_max_tokens_out_of_range():
    """测试 max_tokens 超出范围 (1-4096)"""
    # 测试大于 4096
    response = client.post("/api/chat", json={"message": "hi", "max_tokens": 5000})
    assert response.status_code == 422

    # 测试小于 1
    response = client.post("/api/chat", json={"message": "hi", "max_tokens": 0})
    assert response.status_code == 422


def test_invalid_data_type():
    """测试字段类型错误"""
    # temperature 应该是 float，传一个字符串
    response = client.post(
        "/api/chat", json={"message": "hi", "temperature": "very hot"}
    )
    assert response.status_code == 422
