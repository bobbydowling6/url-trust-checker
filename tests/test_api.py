import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient

from url_checker.api import app


@pytest.fixture
def client():
    return TestClient(app)


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_check_trusted_url(client):
    response = client.post("/check", json={"url": "https://github.com"})
    assert response.status_code == 200
    data = response.json()
    assert data["verdict"] == "trusted"
    assert data["fqdn"] == "github.com"


def test_check_blocklisted_url(client):
    response = client.post("/check", json={"url": "https://evil.example"})
    assert response.status_code == 200
    assert response.json()["verdict"] == "high_risk"
