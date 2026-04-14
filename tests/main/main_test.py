from fastapi.testclient import TestClient

from src.main import app

client: TestClient = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/alive")
    assert response.status_code == 200
    assert response.json() == {"message": "Server alive"}


def test_echo_endpoint() -> None:
    test_payload = {"user": "secure2fa", "message": "Hello"}
    test_headers = {"user-agent": "pytest-test-client"}

    response = client.post("/echo", json=test_payload, headers=test_headers)
    assert response.status_code == 200

    response_data = response.json()
    assert response_data["received_body"] == test_payload
    assert response_data["client_info"]["user_agent"] == "pytest-test-client"
    assert "ip" in response_data["client_info"]
    assert "port" in response_data["client_info"]
