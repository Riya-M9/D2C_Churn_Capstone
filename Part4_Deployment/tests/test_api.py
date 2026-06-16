from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():

    response = client.get("/health")

    assert response.status_code == 200


def test_predict():

    payload = {
        "recency_days": 150,
        "frequency_180d": 1,
        "monetary_180d": 500,
        "return_rate_180d": 0.5,
        "sessions_30d": 1,
        "email_opens_30d": 0
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 200


def test_batch_predict():

    payload = [
        {
            "recency_days": 150,
            "frequency_180d": 1,
            "monetary_180d": 500,
            "return_rate_180d": 0.5,
            "sessions_30d": 1,
            "email_opens_30d": 0
        }
    ]

    response = client.post(
        "/batch_predict",
        json=payload
    )

    assert response.status_code == 200