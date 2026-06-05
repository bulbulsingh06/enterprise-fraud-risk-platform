"""
==============================================================
  Enterprise Financial Risk & Fraud Intelligence Platform
  Step 01 — Data Extraction
  Author: Bulbul Singh
  Environment: Google Colab / Python 3.x
==============================================================
"""

import pandas as pd
import numpy as np
import os

# ── Configuration ─────────────────────────────────────────
DATA_PATH = "./data/raw/"       # Update to your path
OUTPUT_PATH = "./data/cleaned/"

os.makedirs(OUTPUT_PATH, exist_ok=True)

# ── Load All Datasets ──────────────────────────────────────
print("=" * 55)
print("  STEP 01: DATA EXTRACTION")
print("=" * 55)

datasets = {
    "application_train"     : "application_train.csv",
    "bureau"                : "bureau.csv",
    "previous_application"  : "previous_application.csv",
    "installments_payments" : "installments_payments.csv",
    "POS_CASH_balance"      : "POS_CASH_balance.csv",
    "credit_card_balance"   : "credit_card_balance.csv",
    "Churn_Modelling"       : "Churn_Modelling.csv",
}

dataframes = {}

for name, filename in datasets.items():
    filepath = os.path.join(DATA_PATH, filename)
    try:
        df = pd.read_csv(filepath)
        dataframes[name] = df
        print(f"✅ Loaded: {name:30s} | Shape: {str(df.shape):20s} | Size: {df.memory_usage(deep=True).sum() / 1e6:.1f} MB")
    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")

print("\n" + "=" * 55)
print(f"  Total datasets loaded: {len(dataframes)}")
print("=" * 55)

# ── Quick Preview ──────────────────────────────────────────
print("\n📋 QUICK DATA PREVIEW — application_train")
print("-" * 55)
if "application_train" in dataframes:
    df_main = dataframes["application_train"]
    print(f"  Rows    : {df_main.shape[0]:,}")
    print(f"  Columns : {df_main.shape[1]}")
    print(f"  Target distribution:")
    print(df_main["TARGET"].value_counts(normalize=True).map("{:.2%}".format).to_string())
    print(f"\n  First 5 rows:")
    print(df_main.head())
