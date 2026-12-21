from fastapi.testclient import TestClient

from app.core.config import settings
from main import app

client = TestClient(app)


def post(text):
    body = {"student_id": "s1", "text": text, "location": "Block A"}
    return client.post("/api/v1/complaints", json=body).json()


def test_routine_ticket_is_assigned():
    assert post("Wi-Fi is very slow today")["status"] == "assigned"


def test_safety_ticket_waits_for_supervisor():
    ticket = post("Smoke and sparks from a hostel socket")
    assert ticket["status"] == "pending_approval"
    url = f"/api/v1/supervisor/{ticket['ticket_id']}/approval"
    assert client.post(url, json={"approved": True}).status_code == 401
    settings.supervisor_api_key = "test-key"
    res = client.post(url, json={"approved": True}, headers={"X-API-Key": "test-key"})
    assert res.json()["status"] == "assigned"
