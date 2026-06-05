# Data Dictionary — Enterprise Financial Risk & Fraud Intelligence Platform

---

## application_train (Core Dataset — 307,511 rows)

| Column | Type | Description |
|--------|------|-------------|
| `SK_ID_CURR` | int | Unique customer ID (Primary Key) |
| `TARGET` | int | **0** = Non-default, **1** = Default/Fraud |
| `NAME_CONTRACT_TYPE` | str | Cash loans or Revolving loans |
| `CODE_GENDER` | str | M = Male, F = Female, XNA = Not available |
| `FLAG_OWN_CAR` | str | Y/N — owns a car |
| `FLAG_OWN_REALTY` | str | Y/N — owns real estate |
| `CNT_CHILDREN` | int | Number of children |
| `AMT_INCOME_TOTAL` | float | Annual income of the applicant |
| `AMT_CREDIT` | float | Loan credit amount applied for |
| `AMT_ANNUITY` | float | Loan annuity (monthly EMI equivalent) |
| `AMT_GOODS_PRICE` | float | Price of goods for which loan is applied |
| `NAME_INCOME_TYPE` | str | Income source type (Working, Pensioner, etc.) |
| `NAME_EDUCATION_TYPE` | str | Education level of applicant |
| `NAME_FAMILY_STATUS` | str | Marital status |
| `NAME_HOUSING_TYPE` | str | Type of housing |
| `DAYS_BIRTH` | int | Age in days (negative — days before application) |
| `DAYS_EMPLOYED` | int | Days employed (negative = currently employed) |
| `EXT_SOURCE_1/2/3` | float | External credit score (normalized 0–1) |
| `REGION_RATING_CLIENT` | int | Risk rating of client's region (1/2/3) |
| `ORGANIZATION_TYPE` | str | Type of employer organization |

---

## bureau (1,716,428 rows)

| Column | Type | Description |
|--------|------|-------------|
| `SK_ID_BUREAU` | int | Bureau record ID (Primary Key) |
| `SK_ID_CURR` | int | Customer ID (Foreign Key) |
| `CREDIT_ACTIVE` | str | Active / Closed / Bad debt / Sold |
| `CREDIT_CURRENCY` | str | Currency of the credit |
| `DAYS_CREDIT` | int | Days before application credit was reported |
| `CREDIT_DAY_OVERDUE` | int | Days overdue on the credit at reporting |
| `AMT_CREDIT_SUM` | float | Total credit amount |
| `AMT_CREDIT_SUM_DEBT` | float | Current debt on the credit |
| `AMT_CREDIT_SUM_OVERDUE` | float | Current amount overdue |
| `CREDIT_TYPE` | str | Type of credit (Consumer credit, Car loan, etc.) |

---

## previous_application (1,670,214 rows)

| Column | Type | Description |
|--------|------|-------------|
| `SK_ID_PREV` | int | Previous application ID (Primary Key) |
| `SK_ID_CURR` | int | Customer ID (Foreign Key) |
| `NAME_CONTRACT_TYPE` | str | Type of previous loan contract |
| `AMT_APPLICATION` | float | Amount applied for previously |
| `AMT_CREDIT` | float | Amount approved previously |
| `NAME_CONTRACT_STATUS` | str | Approved / Refused / Cancelled / Unused offer |
| `DAYS_DECISION` | int | Days before current application the decision was made |
| `CODE_REJECT_REASON` | str | Reason for rejection (if applicable) |
| `NAME_PRODUCT_TYPE` | str | Type of product |
| `CNT_PAYMENT` | float | Term of previous credit in months |

---

## installments_payments (13,605,401 rows)

| Column | Type | Description |
|--------|------|-------------|
| `SK_ID_PREV` | int | Previous application ID |
| `SK_ID_CURR` | int | Customer ID (Foreign Key) |
| `NUM_INSTALMENT_VERSION` | float | Version of installment schedule |
| `NUM_INSTALMENT_NUMBER` | int | Installment number |
| `DAYS_INSTALMENT` | float | When installment was supposed to be paid |
| `DAYS_ENTRY_PAYMENT` | float | When installment was actually paid |
| `AMT_INSTALMENT` | float | Prescribed installment amount |
| `AMT_PAYMENT` | float | Actual amount paid |

---

## POS_CASH_balance (10,001,358 rows)

| Column | Type | Description |
|--------|------|-------------|
| `SK_ID_PREV` | int | Previous application ID |
| `SK_ID_CURR` | int | Customer ID (Foreign Key) |
| `MONTHS_BALANCE` | int | Month of balance (0 = current, -1 = previous, etc.) |
| `CNT_INSTALMENT` | float | Term of previous credit at this observation |
| `CNT_INSTALMENT_FUTURE` | float | Installments remaining |
| `NAME_CONTRACT_STATUS` | str | Active / Completed / Signed / etc. |
| `SK_DPD` | int | **Days Past Due** — key fraud indicator |
| `SK_DPD_DEF` | int | Days Past Due (DPD) with tolerance |

---

## credit_card_balance (3,840,312 rows)

| Column | Type | Description |
|--------|------|-------------|
| `SK_ID_PREV` | int | Previous application ID |
| `SK_ID_CURR` | int | Customer ID (Foreign Key) |
| `MONTHS_BALANCE` | int | Month of balance relative to application |
| `AMT_BALANCE` | float | Balance during the month |
| `AMT_CREDIT_LIMIT_ACTUAL` | int | Credit limit during the month |
| `AMT_DRAWINGS_CURRENT` | float | Total drawings during the month |
| `AMT_PAYMENT_CURRENT` | float | Payment made during the month |
| `AMT_PAYMENT_TOTAL_CURRENT` | float | Total payment made |
| `SK_DPD` | int | Days Past Due |
| `NAME_CONTRACT_STATUS` | str | Status of the credit card contract |

---

## Churn_Modelling (10,000 rows)

| Column | Type | Description |
|--------|------|-------------|
| `CustomerId` | int | Unique customer identifier |
| `CreditScore` | int | Credit score of the customer |
| `Geography` | str | Country (France / Germany / Spain) |
| `Gender` | str | Male / Female |
| `Age` | int | Customer age |
| `Tenure` | int | Years as customer |
| `Balance` | float | Account balance |
| `NumOfProducts` | int | Number of bank products used |
| `HasCrCard` | int | 1 = Has credit card |
| `IsActiveMember` | int | 1 = Active member |
| `EstimatedSalary` | float | Estimated annual salary |
| `Exited` | int | **1 = Churned, 0 = Retained** (Target variable) |

---

## Key Relationships (Power BI Data Model)

```
application_train (SK_ID_CURR)
    ├── bureau               [SK_ID_CURR]  Many-to-One
    ├── previous_application [SK_ID_CURR]  Many-to-One
    ├── installments_payments[SK_ID_CURR]  Many-to-One
    ├── POS_CASH_balance     [SK_ID_CURR]  Many-to-One
    └── credit_card_balance  [SK_ID_CURR]  Many-to-One
```
