# D2C Churn Prediction API

# Overview

This project provides a FastAPI-based service for customer churn prediction.

The API exposes endpoints that allow internal teams to:

Check service health
Predict churn risk for a single customer
Predict churn risk for multiple customers

# Project Structure

```text
Part4_Deployment
│
├── app
│   ├── main.py
│   └── model.pkl
│
├── tests
│   └── test_api.py
│
├── requirements.txt
├── monitoring_plan.md
└── README.md
```

# Installation

Install required packages:

```bash
pip install -r requirements.txt
```

# Running the API

Navigate to the app directory and start the server:

```bash
python -m uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

# Available Endpoints

# GET /health

Returns service status.

Example Response:

```json
{
  "status": "healthy"
}
```

# POST /predict

Predict churn risk for one customer.

Example Request:

```json
{
  "recency_days": 150,
  "frequency_180d": 1,
  "monetary_180d": 500,
  "return_rate_180d": 0.5,
  "sessions_30d": 1,
  "email_opens_30d": 0
}
```

Example Response:

```json
{
  "churn_probability": 0.67,
  "predicted_class": 1,
  "risk_explanation": "Moderate churn risk."
}
```

# POST /batch_predict

Predict churn risk for multiple customers.

Example Request:

```json
[
  {
    "recency_days": 150,
    "frequency_180d": 1,
    "monetary_180d": 500,
    "return_rate_180d": 0.5,
    "sessions_30d": 1,
    "email_opens_30d": 0
  }
]
```

# Running Tests

Execute:

```bash
pytest
```

Three test cases are included:

Health endpoint test
Single prediction test
Batch prediction test
