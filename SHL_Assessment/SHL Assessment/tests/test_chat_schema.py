from fastapi.testclient import TestClient

from app.main import app


def test_chat_returns_schema_for_vague_query():
    client = TestClient(app)
    response = client.post(
        "/chat",
        json={"messages": [{"role": "user", "content": "I need an assessment."}]},
    )
    assert response.status_code == 200
    payload = response.json()
    assert set(payload) == {"reply", "recommendations", "end_of_conversation"}
    assert payload["recommendations"] == []

