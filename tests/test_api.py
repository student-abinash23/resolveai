import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    res = client.get("/")
    assert res.status_code == 200
    assert res.json()["status"] == "online"

def test_triage_preview():
    res = client.post("/api/tickets/triage-preview?title=VPN+gateway+error&description=Cannot+connect+to+corporate+network")
    assert res.status_code == 200
    data = res.json()
    assert "category" in data
    assert "priority" in data
    assert "confidence_category" in data

def test_create_and_get_ticket():
    payload = {
        "title": "Dual monitor displayport no signal",
        "description": "Second monitor says no display signal when docked to ThinkPad workstation dock.",
        "requester_email": "test.user@company.com",
        "requester_name": "Test User"
    }
    create_res = client.post("/api/tickets/", json=payload)
    assert create_res.status_code == 200
    ticket = create_res.json()
    assert ticket["id"] is not None
    assert ticket["category"] == "Hardware"
    assert ticket["status"] == "Open"

    # Fetch ticket
    get_res = client.get(f"/api/tickets/{ticket['id']}")
    assert get_res.status_code == 200
    assert get_res.json()["title"] == payload["title"]

def test_analytics_summary():
    res = client.get("/api/analytics/summary")
    assert res.status_code == 200
    data = res.json()
    assert "total_tickets" in data
    assert "categories_breakdown" in data
    assert "priorities_breakdown" in data
