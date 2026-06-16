# Data Quality Report

# Introduction

Before starting the exploratory analysis, I reviewed all the datasets to check for missing values, duplicate records, outliers and any possible issues that could affect the analysis or modeling stages later in the project.

The datasets reviewed were:

Customers
Orders
Support Tickets
Web Events
Churn Labels
Intervention History
RFM Snapshot


# Data Quality Findings

# Finding 1: Missing Skin Type Information

While checking the customer dataset, I found that the `skin_type` column contains 401 missing values. This means that around 16.7% of customers have not provided their skin type information. Since skin type could be useful for personalization and customer segmentation, these missing values should be handled carefully during preprocessing.

*Recommendation:* Create an "Unknown" category instead of removing these records.

# Finding 2: Loyalty Tier Values Stored as "None"

The `loyalty_tier` column does not contain missing values, but many records contain the text value `"None"`. I found that 1,386 customers are not enrolled in the loyalty program and are stored under this category.

*Recommendation:* Treat `"None"` as a valid business category rather than a missing value.

# Finding 3: Missing Product Ratings

The orders dataset contains 80 missing values in the `rating` column. These missing ratings may represent customers who chose not to leave a review after receiving their orders.

*Recommendation:* Handle missing ratings separately during feature engineering instead of dropping the records.

# Finding 4: Duplicate-Like Order Records

I identified 12 records with order IDs ending in `_DUP`. These appear to be duplicate-like records intentionally included in the dataset.

*Recommendation:* Review and define duplicate-handling rules before calculating customer-level metrics such as purchase frequency and total spending.

# Finding 5: Extreme Spending Outliers

The order value boxplot showed several unusually large purchases. Most orders are below ₹1,000, but a small number of orders exceed ₹8,000 and some reach nearly ₹25,000. These may represent bulk purchases, special orders or unusual customer behavior.

*Recommendation:* Investigate these records before using spending-based features in predictive models.

# Join Validation

I checked the number of unique customers across all datasets to verify that they can be joined correctly using `customer_id`.

| Dataset              | Unique Customers |
| -------------------- | ---------------- |
| Customers            | 2400             |
| Orders               | 2400             |
| Web Events           | 2400             |
| Churn Labels         | 2400             |
| Intervention History | 2400             |
| Support Tickets      | 1247             |

The support tickets dataset contains fewer customers because not every customer contacted support. No major join issues were found during the validation process.

# Overall Summary

Overall, the datasets are fairly clean and suitable for further analysis and model development. The main issues identified were missing values, duplicate-like order records and a small number of extreme spending outliers. These issues are manageable and can be addressed during preprocessing and feature engineering. Based on the audit, the data is in good condition for exploratory analysis and churn modeling.
