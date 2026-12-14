from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_health_endpoint_reports_database_status():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["database"] == "connected"


def test_sample_analysis_endpoint():
    response = client.get("/analyze/sample")
    assert response.status_code == 200
    payload = response.json()
    assert payload["source"] == "Synthetic sample dataset"
    assert payload["validation"]["rows_accepted"] == 17
    assert payload["findings"]
