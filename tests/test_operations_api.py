from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_operations_read_endpoints_return_stable_shapes():
    assert isinstance(client.get("/dashboard/summary").json()["journey"], list)
    assert isinstance(client.get("/findings").json()["findings"], list)
    assert isinstance(client.get("/customers").json()["customers"], list)
    assert isinstance(client.get("/journeys/summary").json()["journey"], list)
    assert isinstance(client.get("/operations/orders").json()["orders"], list)
    assert isinstance(client.get("/operations/payments").json()["payments"], list)


def test_finding_status_rejects_unknown_values():
    response = client.patch("/findings/1/status", json={"status": "completed"})
    assert response.status_code == 422
