from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_endpoint_returns_200():
    """
    Test that the health endpoint returns a 200 status code.
    """
    response = client.get("/health")
    assert response.status_code == 200


def test_health_endpoint_returns_correct_structure():
    """
    Test that the health endpoint returns the correct JSON structure
    with status and timestamp fields.
    """
    response = client.get("/health")
    data = response.json()

    assert "status" in data
    assert "timestamp" in data
    assert data["status"] == "healthy"
    assert isinstance(data["timestamp"], str)


def test_health_endpoint_timestamp_format():
    """
    Test that the timestamp is in ISO format.
    """
    response = client.get("/health")
    data = response.json()
    timestamp = data["timestamp"]

    # Verify timestamp is a valid ISO format string
    from datetime import datetime
    try:
        datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        timestamp_valid = True
    except ValueError:
        timestamp_valid = False

    assert timestamp_valid, f"Timestamp {timestamp} is not in valid ISO format"
