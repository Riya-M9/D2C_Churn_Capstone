# Model Card

# Model Name

Customer Churn Prediction Model

# Intended Use

This model is designed to identify customers who are likely to churn within the next 60 days.
The predictions can be used to support retention campaigns, customer engagement programs and proactive outreach initiatives.

# Data Used

The model was trained using the provided customer modeling snapshot.
The dataset contains customer demographics, purchase history, engagement metrics, support interactions and marketing activity.

Target Variable: churn_next_60d

Dataset Size: 2400 customers

# Model Selection

Two models were evaluated:

1. Logistic Regression
2. Random Forest

Logistic Regression achieved better validation performance and was selected as the final model.

# Performance

Validation Results (Threshold = 0.40)

Accuracy: 0.8095
Precision: 0.7578
Recall: 0.8299
F1 Score: 0.7922
ROC AUC: 0.8842

The selected threshold prioritizes recall because missing potential churners may be more costly than contacting additional customers.

# Important Features

The most influential features included:

return_rate_180d
negative_ticket_rate_90d
avg_discount_pct_180d
frequency_180d
loyalty_tier_Platinum
marketing_consent_Yes

These features indicate that customer satisfaction, engagement and purchasing behavior play important roles in churn prediction.

# Limitations

Customer behavior can change over time.
Some reasons for churn may not be captured in the available data.
Predictions should not be treated as guarantees.
The model may produce false positives and false negatives.

# Ethical Considerations

Predictions should be used to support customers rather than penalize them.
Customers should not receive unfair treatment based solely on model predictions.
Sensitive personal attributes were not used as prediction targets.
Human review should remain part of important customer retention decisions.

# Monitoring Recommendations

The model should be monitored regularly for:

Changes in churn rates
Changes in feature distributions
Prediction accuracy over time
Performance drift after new customer acquisition campaigns

Periodic retraining is recommended as customer behavior evolves.
