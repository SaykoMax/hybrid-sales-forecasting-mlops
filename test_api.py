import requests

BASE_URL = "http://127.0.0.1:8000"

def test_health():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json()["status"] == "API running"

def test_predict_valid_input():
    sample_input = {
        "data": [[0.5, 1.0]] * 30
    }

    response = requests.post(f"{BASE_URL}/predict", json=sample_input)

    assert response.status_code == 200
    assert "predicted_sales" in response.json()

def test_predict_invalid_input():
    sample_input = {
        "data": [[0.5, 1.0]] * 5
    }

    response = requests.post(f"{BASE_URL}/predict", json=sample_input)

    assert response.status_code == 400