from fastapi.testclient import TestClient

from src.main import app
from src.routers import health

client = TestClient(app)

def test_health_check(monkeypatch):
    # Mock the database and OpenSearch health check functions
    monkeypatch.setattr(health, "check_database", lambda: "Database connection is healthy.")
    monkeypatch.setattr(health, "check_opensearch", lambda: "OpenSearch connection is healthy.")

    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {
        "database": "Database connection is healthy.",
        "opensearch": "OpenSearch connection is healthy.",
    }

def test_health_degraded(monkeypatch):
    # Mock the database and OpenSearch health check functions to simulate failures
    monkeypatch.setattr(health, "check_database", lambda: "Database connection failed.")
    monkeypatch.setattr(health, "check_opensearch", lambda: "OpenSearch connection failed.")

    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {
        "database": "Database connection failed.",
        "opensearch": "OpenSearch connection failed.",
    }