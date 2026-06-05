# DAX Measures — Enterprise Financial Risk & Fraud Intelligence Platform

All custom DAX measures used across the 7 Power BI report pages.

---

## 📊 Core KPI Measures

```dax
-- Total Applications
Total Applications =
COUNTROWS(application_train)

-- Total Credit Exposure
Total Credit Exposure =
SUM(application_train[AMT_CREDIT])

-- Default Rate
Default Rate =
DIVIDE(
    CALCULATE(COUNTROWS(application_train), application_train[TARGET] = 1),
    COUNTROWS(application_train),
    0
)

-- Default Rate % (Formatted)
Default Rate % =
FORMAT([Default Rate], "0.00%")

-- Total Fraud Count
Fraud Count =
CALCULATE(
    COUNTROWS(application_train),
    application_train[TARGET] = 1
)

-- Non-Fraud Count
Non Fraud Count =
CALCULATE(
    COUNTROWS(application_train),
    application_train[TARGET] = 0
)

-- Average Credit Amount
Avg Credit Amount =
AVERAGE(application_train[AMT_CREDIT])

-- Average Income
Avg Income =
AVERAGE(application_train[AMT_INCOME_TOTAL])

-- Credit to Income Ratio
Credit to Income Ratio =
DIVIDE(
    SUM(application_train[AMT_CREDIT]),
    SUM(application_train[AMT_INCOME_TOTAL]),
    0
)

-- Average Annuity
Avg Annuity =
AVERAGE(application_train[AMT_ANNUITY])

-- Total Annuity
Total Annuity =
SUM(application_train[AMT_ANNUITY])
```

---

## 📊 Loan Performance Measures

```dax
-- Cash Loan Count
Cash Loan Count =
CALCULATE(
    COUNTROWS(application_train),
    application_train[NAME_CONTRACT_TYPE] = "Cash loans"
)

-- Revolving Loan Count
Revolving Loan Count =
CALCULATE(
    COUNTROWS(application_train),
    application_train[NAME_CONTRACT_TYPE] = "Revolving loans"
)

-- Cash Loan Share %
Cash Loan Share =
DIVIDE([Cash Loan Count], [Total Applications], 0)

-- Total Installments Due
Total Installments Due =
SUM(installments_payments[AMT_INSTALMENT])

-- Total Installments Paid
Total Installments Paid =
SUM(installments_payments[AMT_PAYMENT])

-- Payment Rate
Payment Rate =
DIVIDE([Total Installments Paid], [Total Installments Due], 0)

-- Total Shortfall
Total Shortfall =
SUMX(
    installments_payments,
    MAX(installments_payments[AMT_INSTALMENT] - installments_payments[AMT_PAYMENT], 0)
)

-- Max Days Past Due
Max DPD =
MAX(POS_CASH_balance[SK_DPD])

-- Avg Days Past Due
Avg DPD =
AVERAGE(POS_CASH_balance[SK_DPD])
```

---

## 📊 Risk Segmentation Measures

```dax
-- High Risk Customers (Credit > 500K & Default)
High Risk Count =
CALCULATE(
    COUNTROWS(application_train),
    application_train[TARGET] = 1,
    application_train[AMT_CREDIT] > 500000
)

-- Low Risk Customers
Low Risk Count =
CALCULATE(
    COUNTROWS(application_train),
    application_train[TARGET] = 0,
    application_train[AMT_CREDIT] <= 200000
)

-- Bureau Active Credits
Active Bureau Credits =
CALCULATE(
    COUNTROWS(bureau),
    bureau[CREDIT_ACTIVE] = "Active"
)

-- Total Overdue Bureau Amount
Total Bureau Overdue =
SUM(bureau[AMT_CREDIT_SUM_OVERDUE])
```

---

## 📊 Dynamic & Context-Aware Measures

```dax
-- Selected Contract Type Fraud Rate
Selected Contract Fraud Rate =
VAR SelectedType = SELECTEDVALUE(application_train[NAME_CONTRACT_TYPE])
RETURN
IF(
    ISBLANK(SelectedType),
    [Default Rate],
    CALCULATE(
        [Default Rate],
        application_train[NAME_CONTRACT_TYPE] = SelectedType
    )
)

-- YoY Credit Growth (if date table connected)
-- Credit Growth YoY =
-- DIVIDE(
--     [Total Credit Exposure] - CALCULATE([Total Credit Exposure], SAMEPERIODLASTYEAR('Date'[Date])),
--     CALCULATE([Total Credit Exposure], SAMEPERIODLASTYEAR('Date'[Date])),
--     0
-- )

-- Fraud Rate vs Benchmark
Fraud vs Benchmark =
VAR Benchmark = 0.05   -- Industry benchmark 5%
VAR CurrentRate = [Default Rate]
RETURN
IF(CurrentRate > Benchmark, "Above Benchmark ⚠️", "Within Benchmark ✅")
```
