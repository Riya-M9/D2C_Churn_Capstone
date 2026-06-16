# Error Analysis

# Overview

To better understand model behavior, I reviewed customers that were incorrectly classified by the final churn prediction model.

The analysis focuses on two types of errors:

False Positives: Customers predicted to churn but who actually did not churn.
False Negatives: Customers predicted not to churn but who actually churned.

# False Positive Examples

# CUST00027

The model predicted this customer would churn with a probability of 0.498, but the customer did not churn.

Possible reason:

The customer had a very high return rate, which is a strong churn signal.
However, the customer remained active despite these risk indicators.

# CUST00100

The model predicted churn with a probability of 0.682.

Possible reason:

The customer displayed several characteristics commonly associated with churn.
The model may have overestimated the impact of those risk factors.

# CUST00144

The customer was predicted to churn but remained active.

Possible reason:

Customer behavior resembled previous churned customers.
The model likely detected risk patterns that did not ultimately result in churn.

# CUST00165

The predicted probability was relatively close to the decision threshold.

Possible reason:
The customer appears to be a borderline case where small behavioral changes could influence the prediction.

# CUST00177

The model predicted churn with high confidence (0.761).

Possible reason:
Strong churn-related signals were present, but the customer may have responded positively to promotions or other retention efforts.

# False Negative Examples

# CUST00093

The model predicted this customer would remain active, but the customer churned.

Possible reason:
The customer did not display strong churn signals before leaving.

# CUST00157

The model assigned a low churn probability (0.218).

Possible reason:
Some churn drivers may not be captured in the available dataset.

# CUST00188

The customer churned unexpectedly despite appearing relatively stable based on observed features.

Possible reason:
External factors not included in the data may have influenced the decision to leave.

# CUST00267

The model failed to identify this churn event.

Possible reason:
The customer may have shown limited warning signs prior to churn.

# CUST00327

The model assigned a very low churn probability (0.111), but the customer still churned.

Possible reason:
Churn can sometimes occur suddenly and may not always be predictable using historical behavioral data.

# Key Findings

The false positive cases suggest that the model may occasionally classify high-risk customers as churners even when they remain active.
The false negative cases indicate that some churn events are difficult to predict because not all customer motivations are captured in transactional and engagement data.

Overall, the model demonstrates strong performance, but these examples highlight the importance of combining predictive models with business judgment when making retention decisions.
