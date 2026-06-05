-- ==============================================================
--   Enterprise Financial Risk & Fraud Intelligence Platform
--   SQL Script 03 — Business Analysis Queries
--   Author: Bulbul Singh
-- ==============================================================

USE financial_risk_db;

-- ── 1. Default Rate Overall ───────────────────────────────
SELECT
    COUNT(*)                                        AS Total_Applications,
    SUM(TARGET)                                     AS Total_Defaults,
    ROUND(SUM(TARGET) / COUNT(*) * 100, 2)          AS Default_Rate_Pct,
    COUNT(*) - SUM(TARGET)                          AS Non_Default_Count
FROM application_train;

-- ── 2. Default Rate by Contract Type ─────────────────────
SELECT
    NAME_CONTRACT_TYPE,
    COUNT(*)                                        AS Total,
    SUM(TARGET)                                     AS Defaults,
    ROUND(SUM(TARGET) / COUNT(*) * 100, 2)          AS Default_Rate_Pct,
    ROUND(SUM(AMT_CREDIT), 2)                       AS Total_Credit_Exposure
FROM application_train
GROUP BY NAME_CONTRACT_TYPE
ORDER BY Default_Rate_Pct DESC;

-- ── 3. Credit Exposure by Income Type ────────────────────
SELECT
    NAME_INCOME_TYPE,
    COUNT(*)                                        AS Applicants,
    ROUND(AVG(AMT_INCOME_TOTAL), 2)                 AS Avg_Income,
    ROUND(AVG(AMT_CREDIT), 2)                       AS Avg_Credit,
    ROUND(SUM(AMT_CREDIT), 2)                       AS Total_Exposure,
    ROUND(SUM(TARGET) / COUNT(*) * 100, 2)          AS Default_Rate_Pct
FROM application_train
GROUP BY NAME_INCOME_TYPE
ORDER BY Total_Exposure DESC;

-- ── 4. High Risk Customers (Default + High Credit) ────────
SELECT
    SK_ID_CURR,
    NAME_CONTRACT_TYPE,
    AMT_CREDIT,
    AMT_INCOME_TOTAL,
    ROUND(AMT_CREDIT / AMT_INCOME_TOTAL, 2)         AS Credit_to_Income_Ratio,
    NAME_EDUCATION_TYPE,
    NAME_INCOME_TYPE,
    DAYS_EMPLOYED
FROM application_train
WHERE TARGET = 1
  AND AMT_CREDIT > 500000
ORDER BY AMT_CREDIT DESC
LIMIT 50;

-- ── 5. Overdue Analysis from POS Cash Balance ─────────────
SELECT
    p.SK_ID_CURR,
    a.NAME_CONTRACT_TYPE,
    a.AMT_CREDIT,
    MAX(p.SK_DPD)                                   AS Max_Days_Past_Due,
    AVG(p.SK_DPD)                                   AS Avg_Days_Past_Due,
    COUNT(*)                                        AS Months_Tracked
FROM POS_CASH_balance p
JOIN application_train a ON p.SK_ID_CURR = a.SK_ID_CURR
WHERE p.SK_DPD > 0
GROUP BY p.SK_ID_CURR, a.NAME_CONTRACT_TYPE, a.AMT_CREDIT
HAVING Max_Days_Past_Due > 30
ORDER BY Max_Days_Past_Due DESC
LIMIT 100;

-- ── 6. Installment Payment Behavior ───────────────────────
SELECT
    i.SK_ID_CURR,
    COUNT(*)                                        AS Total_Installments,
    SUM(i.AMT_INSTALMENT)                           AS Total_Due,
    SUM(i.AMT_PAYMENT)                              AS Total_Paid,
    ROUND(SUM(i.AMT_PAYMENT) / SUM(i.AMT_INSTALMENT) * 100, 2) AS Payment_Rate_Pct,
    SUM(CASE WHEN i.AMT_PAYMENT < i.AMT_INSTALMENT
             THEN i.AMT_INSTALMENT - i.AMT_PAYMENT ELSE 0 END)  AS Total_Shortfall,
    a.TARGET
FROM installments_payments i
JOIN application_train a ON i.SK_ID_CURR = a.SK_ID_CURR
GROUP BY i.SK_ID_CURR, a.TARGET
ORDER BY Total_Shortfall DESC
LIMIT 100;

-- ── 7. Bureau Credit History Summary ─────────────────────
SELECT
    b.SK_ID_CURR,
    COUNT(DISTINCT b.SK_ID_BUREAU)                  AS Total_Bureau_Records,
    SUM(CASE WHEN b.CREDIT_ACTIVE = 'Active'
             THEN 1 ELSE 0 END)                     AS Active_Credits,
    SUM(CASE WHEN b.CREDIT_ACTIVE = 'Closed'
             THEN 1 ELSE 0 END)                     AS Closed_Credits,
    SUM(b.AMT_CREDIT_SUM_OVERDUE)                   AS Total_Overdue_Amount,
    MAX(b.CREDIT_DAY_OVERDUE)                       AS Max_Days_Overdue,
    a.TARGET
FROM bureau b
JOIN application_train a ON b.SK_ID_CURR = a.SK_ID_CURR
GROUP BY b.SK_ID_CURR, a.TARGET
ORDER BY Total_Overdue_Amount DESC
LIMIT 100;

-- ── 8. Monthly Fraud Trend ────────────────────────────────
SELECT
    NAME_CONTRACT_TYPE,
    NAME_INCOME_TYPE,
    COUNT(*)                                        AS Applications,
    SUM(TARGET)                                     AS Fraud_Count,
    ROUND(SUM(TARGET) / COUNT(*) * 100, 2)          AS Fraud_Rate_Pct,
    ROUND(AVG(AMT_CREDIT), 2)                       AS Avg_Credit_Amount
FROM application_train
GROUP BY NAME_CONTRACT_TYPE, NAME_INCOME_TYPE
HAVING Fraud_Count > 10
ORDER BY Fraud_Rate_Pct DESC;

-- ── 9. Top 10 Organization Types by Default Risk ──────────
SELECT
    ORGANIZATION_TYPE,
    COUNT(*)                                        AS Total_Applicants,
    SUM(TARGET)                                     AS Defaults,
    ROUND(SUM(TARGET) / COUNT(*) * 100, 2)          AS Default_Rate_Pct,
    ROUND(AVG(AMT_INCOME_TOTAL), 2)                 AS Avg_Income
FROM application_train
GROUP BY ORGANIZATION_TYPE
ORDER BY Default_Rate_Pct DESC
LIMIT 10;

-- ── 10. Credit Exposure Summary (Power BI KPI Source) ────
SELECT
    ROUND(SUM(AMT_CREDIT), 2)                       AS Total_Credit_Exposure,
    ROUND(AVG(AMT_CREDIT), 2)                       AS Avg_Credit,
    ROUND(MIN(AMT_CREDIT), 2)                       AS Min_Credit,
    ROUND(MAX(AMT_CREDIT), 2)                       AS Max_Credit,
    COUNT(*)                                        AS Total_Customers,
    ROUND(SUM(TARGET) / COUNT(*) * 100, 2)          AS Overall_Default_Rate
FROM application_train;
