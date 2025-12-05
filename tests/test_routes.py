import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import auth
client = TestClient(app)
@pytest.fixture
def token():
    # create a token using the same helper as the app
    token = auth.create_access_token({"sub": "vetty_intern"})
    return token

def test_health():
    r = client.get("/health")
    assert r.status_code in (200, 503)  
    assert "app" in r.json()

def test_version():
    r = client.get("/version")
    assert r.status_code == 200
    assert "version" in r.json()

def test_protected_without_token():
    r = client.get("/coins")
    assert r.status_code == 401

def test_protected_with_token(token, monkeypatch):
    sample = [{"id": "bitcoin", "name": "Bitcoin", "symbol": "btc", "current_price": 1000}]
    from app import api_client
    monkeypatch.setattr(api_client.CoinGeckoClient, "list_coins", lambda self, vs_currency, page, per_page: sample)
    headers = {"Authorization": f"Bearer {token}"}
    r = client.get("/coins?page_num=1&per_page=1", headers=headers)
    assert r.status_code == 200
    body = r.json()
    assert body["page"] == 1
    assert body["per_page"] == 1
    assert len(body["coins"]) == 1
