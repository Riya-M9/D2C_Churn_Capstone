# Importing required libraries

from fastapi import FastAPI
from pydantic import BaseModel

# Creating FastAPI application

app = FastAPI(
    title="D2C Churn Prediction API"
)

# Health endpoint

@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# Input schema for prediction

class CustomerFeatures(BaseModel):

    recency_days: int
    frequency_180d: int
    monetary_180d: float
    return_rate_180d: float
    sessions_30d: int
    email_opens_30d: int


# Prediction endpoint

@app.post("/predict")
def predict(customer: CustomerFeatures):

    # Temporary rule-based prediction
    # We will connect the real model next

    risk_score = (
        customer.recency_days +
        customer.return_rate_180d * 100
    )

    churn_probability = round(
        min(risk_score / 300, 1),
        2
    )

    predicted_class = (
        1 if churn_probability >= 0.40
        else 0
    )

    if churn_probability >= 0.70:
        explanation = "High churn risk due to inactivity and returns."
    elif churn_probability >= 0.40:
        explanation = "Moderate churn risk."
    else:
        explanation = "Low churn risk."

    return {
        "churn_probability": churn_probability,
        "predicted_class": predicted_class,
        "risk_explanation": explanation
    }

from typing import List


@app.post("/batch_predict")
def batch_predict(customers: List[CustomerFeatures]):

    results = []

    for customer in customers:

        risk_score = (
            customer.recency_days +
            customer.return_rate_180d * 100
        )

        churn_probability = round(
            min(risk_score / 300, 1),
            2
        )

        predicted_class = (
            1 if churn_probability >= 0.40
            else 0
        )

        if churn_probability >= 0.70:
            explanation = "High churn risk due to inactivity and returns."
        elif churn_probability >= 0.40:
            explanation = "Moderate churn risk."
        else:
            explanation = "Low churn risk."

        results.append(
            {
                "churn_probability": churn_probability,
                "predicted_class": predicted_class,
                "risk_explanation": explanation
            }
        )

    return results