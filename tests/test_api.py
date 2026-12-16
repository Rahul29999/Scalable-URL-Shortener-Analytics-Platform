import os
from uuid import uuid4
os.environ["DATABASE_URL"] = "sqlite:///./test_shortener.db"

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_and_analytics():
    alias = "t" + uuid4().hex[:10]
    response = client.post("/api/urls", json={"url": "https://example.com/path", "custom_alias": alias})
    assert response.status_code == 201
    assert response.json()["code"] == alias
    stats = client.get(f"/api/urls/{alias}")
    assert stats.status_code == 200
    assert stats.json()["click_count"] == 0

def test_duplicate_alias_conflict():
    alias = "d" + uuid4().hex[:10]
    client.post("/api/urls", json={"url": "https://example.org", "custom_alias": alias})
    response = client.post("/api/urls", json={"url": "https://example.net", "custom_alias": alias})
    assert response.status_code == 409

def test_unknown_short_code_404():
    response = client.get("/missingcode", follow_redirects=False)
    assert response.status_code == 404

def test_invalid_alias_rejected():
    response = client.post("/api/urls", json={"url": "https://example.com", "custom_alias": "x"})
    assert response.status_code == 422

def test_redirect_increments_click_count():
    alias = "r" + uuid4().hex[:10]
    created = client.post("/api/urls", json={"url": "https://example.com/landing", "custom_alias": alias})
    assert created.status_code == 201
    redirected = client.get(f"/{alias}", follow_redirects=False)
    assert redirected.status_code == 307
    assert redirected.headers["location"] == "https://example.com/landing"
    stats = client.get(f"/api/urls/{alias}")
    assert stats.json()["click_count"] == 1
