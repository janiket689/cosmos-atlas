from app.main import app
from fastapi.testclient import TestClient


def test_health_check() -> None:
    client = TestClient(app)

    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_database_health_check() -> None:
    client = TestClient(app)

    response = client.get("/api/v1/db-health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_root() -> None:
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"name": "Cosmos Atlas API", "status": "running"}


def test_docs_routes_are_available() -> None:
    client = TestClient(app)

    assert client.get("/docs").status_code == 200
    assert client.get("/redoc").status_code == 200
    assert client.get("/openapi.json").status_code == 200
