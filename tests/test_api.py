from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_metrics_endpoint_returns_expected_payload() -> None:
    response = client.get("/metrics")
    assert response.status_code == 200
    payload = response.json()
    assert payload["total_rides"] > 0
    assert payload["average_fare"] > 0
    assert 0 <= payload["peak_hour"] <= 23


def test_top_drivers_limit_validation() -> None:
    response = client.get("/top-drivers?limit=25")
    assert response.status_code == 422
