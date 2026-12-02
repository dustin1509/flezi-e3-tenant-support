from fastapi.testclient import TestClient

from src.apis.create_app import create_app

client = TestClient(create_app())


def test_health_and_index():
    assert client.get("/health").json() == {"status": "ok"}
    response = client.get("/")
    assert response.status_code == 200
    assert "Tenant Support Assistant" in response.text


def test_demo_questions():
    questions = client.get("/api/demo-questions").json()
    assert isinstance(questions, list) and questions


def test_reset_session():
    assert client.post("/api/chat/reset", json={"session_id": "abc"}).json() == {"status": "reset"}


def test_chat_rejects_empty_message():
    assert client.post("/api/chat", json={"session_id": "abc", "message": ""}).status_code == 422
