-- ==============================================================
--   Enterprise Financial Risk & Fraud Intelligence Platform
--   SQL Script 01 — Create Tables
--   Author: Bulbul Singh
-- ==============================================================

CREATE DATABASE IF NOT EXISTS financial_risk_db;
USE financial_risk_db;

-- ── 1. Main Application Table ──────────────────────────────
CREATE TABLE IF NOT EXISTS application_train (
    SK_ID_CURR          BIGINT PRIMARY KEY,
    TARGET              TINYINT          COMMENT '1=Default/Fraud, 0=Non-default',
    NAME_CONTRACT_TYPE  VARCHAR(50),
    CODE_GENDER         VARCHAR(10),
    FLAG_OWN_CAR        VARCHAR(5),
    FLAG_OWN_REALTY     VARCHAR(5),
    CNT_CHILDREN        INT,
    AMT_INCOME_TOTAL    DECIMAL(18,2),
    AMT_CREDIT          DECIMAL(18,2),
    AMT_ANNUITY         DECIMAL(18,2),
    AMT_GOODS_PRICE     DECIMAL(18,2),
    NAME_INCOME_TYPE    VARCHAR(100),
    NAME_EDUCATION_TYPE VARCHAR(100),
    NAME_FAMILY_STATUS  VARCHAR(100),
    NAME_HOUSING_TYPE   VARCHAR(100),
    DAYS_BIRTH          INT              COMMENT 'Negative — days before application',
    DAYS_EMPLOYED       INT              COMMENT 'Negative = employed, positive = unemployed',
    DAYS_REGISTRATION   DECIMAL(10,2),
    DAYS_ID_PUBLISH     INT,
    EXT_SOURCE_1        DECIMAL(10,6),
    EXT_SOURCE_2        DECIMAL(10,6),
    EXT_SOURCE_3        DECIMAL(10,6),
    REGION_RATING_CLIENT INT,
    ORGANIZATION_TYPE   VARCHAR(100),
    created_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ── 2. Bureau Table ───────────────────────────────────────
CREATE TABLE IF NOT EXISTS bureau (
    SK_ID_BUREAU        BIGINT PRIMARY KEY,
    SK_ID_CURR          BIGINT,
    CREDIT_ACTIVE       VARCHAR(50),
    CREDIT_CURRENCY     VARCHAR(20),
    DAYS_CREDIT         INT,
    CREDIT_DAY_OVERDUE  INT,
    DAYS_CREDIT_ENDDATE DECIMAL(10,2),
    AMT_CREDIT_MAX_OVERDUE DECIMAL(18,2),
    CNT_CREDIT_PROLONG  INT,
    AMT_CREDIT_SUM      DECIMAL(18,2),
    AMT_CREDIT_SUM_DEBT DECIMAL(18,2),
    AMT_CREDIT_SUM_LIMIT DECIMAL(18,2),
    AMT_CREDIT_SUM_OVERDUE DECIMAL(18,2),
    CREDIT_TYPE         VARCHAR(100),
    DAYS_CREDIT_UPDATE  INT,
    FOREIGN KEY (SK_ID_CURR) REFERENCES application_train(SK_ID_CURR)
);

-- ── 3. Previous Application Table ────────────────────────
CREATE TABLE IF NOT EXISTS previous_application (
    SK_ID_PREV          BIGINT PRIMARY KEY,
    SK_ID_CURR          BIGINT,
    NAME_CONTRACT_TYPE  VARCHAR(50),
    AMT_ANNUITY         DECIMAL(18,2),
    AMT_APPLICATION     DECIMAL(18,2),
    AMT_CREDIT          DECIMAL(18,2),
    AMT_DOWN_PAYMENT    DECIMAL(18,2),
    AMT_GOODS_PRICE     DECIMAL(18,2),
    NAME_CONTRACT_STATUS VARCHAR(50),
    DAYS_DECISION       INT,
    NAME_PAYMENT_TYPE   VARCHAR(100),
    CODE_REJECT_REASON  VARCHAR(50),
    NAME_CLIENT_TYPE    VARCHAR(50),
    NAME_PRODUCT_TYPE   VARCHAR(50),
    CHANNEL_TYPE        VARCHAR(100),
    CNT_PAYMENT         DECIMAL(10,2),
    NAME_YIELD_GROUP    VARCHAR(50),
    PRODUCT_COMBINATION VARCHAR(100),
    DAYS_FIRST_DRAWING  DECIMAL(10,2),
    DAYS_FIRST_DUE      DECIMAL(10,2),
    DAYS_LAST_DUE       DECIMAL(10,2),
    DAYS_TERMINATION    DECIMAL(10,2),
    NFLAG_INSURED_ON_APPROVAL DECIMAL(5,2),
    FOREIGN KEY (SK_ID_CURR) REFERENCES application_train(SK_ID_CURR)
);

-- ── 4. Installments Payments Table ───────────────────────
CREATE TABLE IF NOT EXISTS installments_payments (
    id                  BIGINT AUTO_INCREMENT PRIMARY KEY,
    SK_ID_PREV          BIGINT,
    SK_ID_CURR          BIGINT,
    NUM_INSTALMENT_VERSION DECIMAL(10,2),
    NUM_INSTALMENT_NUMBER INT,
    DAYS_INSTALMENT     DECIMAL(10,2),
    DAYS_ENTRY_PAYMENT  DECIMAL(10,2),
    AMT_INSTALMENT      DECIMAL(18,2),
    AMT_PAYMENT         DECIMAL(18,2),
    FOREIGN KEY (SK_ID_CURR) REFERENCES application_train(SK_ID_CURR)
);

-- ── 5. POS CASH Balance Table ─────────────────────────────
CREATE TABLE IF NOT EXISTS POS_CASH_balance (
    id                  BIGINT AUTO_INCREMENT PRIMARY KEY,
    SK_ID_PREV          BIGINT,
    SK_ID_CURR          BIGINT,
    MONTHS_BALANCE      INT,
    CNT_INSTALMENT      DECIMAL(10,2),
    CNT_INSTALMENT_FUTURE DECIMAL(10,2),
    NAME_CONTRACT_STATUS VARCHAR(50),
    SK_DPD              INT              COMMENT 'Days Past Due',
    SK_DPD_DEF          INT,
    FOREIGN KEY (SK_ID_CURR) REFERENCES application_train(SK_ID_CURR)
);

-- ── 6. Credit Card Balance Table ─────────────────────────
CREATE TABLE IF NOT EXISTS credit_card_balance (
    id                  BIGINT AUTO_INCREMENT PRIMARY KEY,
    SK_ID_PREV          BIGINT,
    SK_ID_CURR          BIGINT,
    MONTHS_BALANCE      INT,
    AMT_BALANCE         DECIMAL(18,2),
    AMT_CREDIT_LIMIT_ACTUAL INT,
    AMT_DRAWINGS_ATM_CURRENT DECIMAL(18,2),
    AMT_DRAWINGS_CURRENT DECIMAL(18,2),
    AMT_DRAWINGS_OTHER_CURRENT DECIMAL(18,2),
    AMT_DRAWINGS_POS_CURRENT DECIMAL(18,2),
    AMT_INST_MIN_REGULARITY DECIMAL(18,2),
    AMT_PAYMENT_CURRENT DECIMAL(18,2),
    AMT_PAYMENT_TOTAL_CURRENT DECIMAL(18,2),
    AMT_RECEIVABLE_PRINCIPAL DECIMAL(18,2),
    AMT_RECIVABLE       DECIMAL(18,2),
    AMT_TOTAL_RECEIVABLE DECIMAL(18,2),
    NAME_CONTRACT_STATUS VARCHAR(50),
    SK_DPD              INT,
    SK_DPD_DEF          INT,
    FOREIGN KEY (SK_ID_CURR) REFERENCES application_train(SK_ID_CURR)
);

-- ── Indexes for performance ───────────────────────────────
CREATE INDEX idx_bureau_curr       ON bureau(SK_ID_CURR);
CREATE INDEX idx_prev_app_curr     ON previous_application(SK_ID_CURR);
CREATE INDEX idx_installments_curr ON installments_payments(SK_ID_CURR);
CREATE INDEX idx_pos_cash_curr     ON POS_CASH_balance(SK_ID_CURR);
CREATE INDEX idx_cc_balance_curr   ON credit_card_balance(SK_ID_CURR);
CREATE INDEX idx_target            ON application_train(TARGET);
CREATE INDEX idx_contract_type     ON application_train(NAME_CONTRACT_TYPE);

SELECT 'All tables created successfully!' AS Status;
