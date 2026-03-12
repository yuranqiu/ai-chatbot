from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/api/")
    assert response.status_code == 200
    assert response.json() == {"message": "AI 问答机器人 v1.0", "version": "1.0.0"}


def test_read_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_read_info():
    response = client.get("/api/info")
    assert response.status_code == 200
    assert "platform" in response.json()
    assert "version" in response.json()
    assert "machine" in response.json()
    assert "processor" in response.json()
    assert "python_version" in response.json()
