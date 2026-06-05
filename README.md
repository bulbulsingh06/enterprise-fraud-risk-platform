# Enterprise Financial Risk & Fraud Intelligence Platform

## Overview

This project presents an end-to-end Financial Risk & Fraud Analytics solution built using Python, SQL, and Power BI. The platform integrates multiple financial datasets to analyze customer credit behavior, repayment performance, default risk, fraud patterns, and portfolio exposure.

The objective is to help financial institutions make data-driven lending decisions, identify high-risk customers, monitor fraud activity, and improve portfolio management.

---

## Business Objective

The project aims to:

* Identify high-risk customers and potential defaulters
* Analyze customer credit exposure
* Monitor loan repayment performance
* Detect fraud indicators and suspicious transactions
* Support risk-based lending decisions
* Deliver executive-level business insights

---

## Datasets Used

* application_train
* bureau
* previous_application
* installments_payments
* POS_CASH_balance
* credit_card_balance
* Churn_Modelling
* Credit Card Fraud Dataset

---

## Tools & Technologies

### Programming & Data Processing

* Python
* Google Colab
* Pandas
* NumPy
* Matplotlib

### Business Intelligence

* Power BI
* DAX
* Power Query

### Database

* MySQL (ETL Architecture & Querying)

---

## ETL Process

### Extract

Loaded raw datasets into Google Colab.

### Transform

Performed:

* Missing value treatment
* Duplicate validation
* Datatype correction
* Outlier analysis
* Data quality checks
* Dataset optimization

### Load

Loaded cleaned datasets into:

* Power BI
* MySQL

---

## Data Cleaning Performed

### Data Quality Assessment

Performed:

* Structure validation
* Missing value identification
* Statistical profiling

### Missing Value Treatment

Numerical Columns:

* Median Imputation

Categorical Columns:

* Unknown Category Imputation

### Duplicate Validation

* Duplicate detection
* Record verification

### Datatype Validation

Validated:

* Integer columns
* Float columns
* Categorical columns

### Outlier Analysis

Conducted IQR-based analysis on:

* AMT_INCOME_TOTAL
* AMT_CREDIT
* AMT_ANNUITY
* AMT_GOODS_PRICE

Outliers were retained because they represented genuine financial transactions rather than data-entry errors.

---

## Dashboard Pages

### 1. Executive Overview

Provides a high-level summary of:

* Total Customers
* Total Defaulters
* Default Rate
* Total Credit Exposure
* Average Income

### 2. Credit Exposure Analysis

Analyzes:

* Credit by Education Type
* Credit by Income Type
* Credit Exposure Distribution
* Customer Segmentation

### 3. Loan Performance & Repayment Analysis

Analyzes:

* Installment Trends
* Average Payments
* Delinquency Metrics
* Loan Portfolio Performance

### 4. Fraud Intelligence & Portfolio Summary

Analyzes:

* Fraud Transactions
* Fraud Rate
* Credit Portfolio Status
* Previous Application Status

### 5. AI Risk Insights

Utilizes:

* Decomposition Tree
* Root Cause Analysis
* Risk Driver Investigation

### 6. Contract Type Deep Dive

Drill-through page providing:

* Contract-specific KPIs
* Credit Analysis
* Customer Demographics
* Occupation Analysis

### 7. Executive Insights & Recommendations

Summarizes:

* Key Findings
* Risk Assessment
* Business Recommendations
* Project Outcomes

---

## Key Insights

* Analyzed 308K+ customer records
* Default Rate: 8.07%
* Fraud Rate: 0.17%
* Total Credit Exposure: 184B+
* Consumer Credit contributes the highest exposure
* Cash Loans represent the majority of customer contracts
* Lower education segments show higher default tendencies

---

## Business Recommendations

* Strengthen approval controls for high-risk applicants
* Enhance fraud monitoring using anomaly detection
* Improve delinquency management strategies
* Implement proactive risk scoring models
* Diversify portfolio exposure across customer segments

---

## Skills Demonstrated

* Data Cleaning
* ETL Development
* Data Transformation
* Data Modeling
* Power BI Dashboard Development
* DAX
* SQL
* Business Intelligence
* Risk Analytics
* Fraud Analytics
* Financial Analytics
* Data Visualization

---

## Project Resources

### Raw Datasets

https://drive.google.com/drive/folders/1YEuSlmxYqXPfgAaXYVlvV3lQsgT6MsyW?usp=sharing

### Power BI Dashboard (.pbix)

https://drive.google.com/file/d/1Xm4WAe_6Az-Lc_cw54G-MY-Kw0VBamah/view?usp=sharing

### Full Project Video Explanation

https://drive.google.com/file/d/1oHtn2Gjee2R8x8aXHxzFksoEcHHqWFFj/view?usp=sharing

The video covers:

* Project Overview
* Data Collection
* ETL Process
* Data Cleaning
* Data Modeling
* DAX Measures
* Dashboard Development
* AI Insights
* Fraud Analytics
* Business Recommendations

---

## Contact

Bulbul Singh

LinkedIn:

https://www.linkedin.com/in/bulbul-singh-77b3a6201/

Email:

[singhbulbul485@gmail.com](mailto:singhbulbul485@gmail.com)

---

## Open To Opportunities

I am actively seeking opportunities in:

* Data Analyst
* Business Analyst
* Power BI Developer
* Business Intelligence Analyst

Feel free to connect with me on LinkedIn or reach out via email.

If you found this project valuable, please consider giving the repository a star.
