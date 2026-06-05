"""
==============================================================
  Enterprise Financial Risk & Fraud Intelligence Platform
  Step 04 — Export All Cleaned Datasets
  Author: Bulbul Singh
  Environment: Google Colab / Python 3.x
==============================================================
"""

import pandas as pd
import numpy as np
import os

os.makedirs("./data/cleaned/", exist_ok=True)

print("=" * 55)
print("  STEP 04: EXPORT ALL CLEANED DATASETS")
print("=" * 55)

def clean_and_export(filepath, output_name, key_num_cols=None, threshold=0.40):
    """Generic cleaning pipeline for any dataset."""
    print(f"\n🔄 Processing: {output_name}")
    try:
        df = pd.read_csv(filepath)
        original_shape = df.shape
        print(f"   Raw shape: {original_shape}")

        # Drop high-missing columns
        df = df[df.columns[df.isnull().mean() < threshold]]

        # Fill numerical nulls with median
        num_cols = df.select_dtypes(include=[np.number]).columns
        for col in num_cols:
            if df[col].isnull().sum() > 0:
                df[col].fillna(df[col].median(), inplace=True)

        # Fill categorical nulls with Unknown
        cat_cols = df.select_dtypes(include='object').columns
        for col in cat_cols:
            df[col].fillna('Unknown', inplace=True)

        # Remove duplicates
        df.drop_duplicates(inplace=True)

        out_path = f"./data/cleaned/{output_name}"
        df.to_csv(out_path, index=False)
        print(f"   Clean shape: {df.shape}")
        print(f"   Rows removed: {original_shape[0] - df.shape[0]:,}")
        print(f"   ✅ Exported to: {out_path}")
        return df

    except FileNotFoundError:
        print(f"   ❌ File not found: {filepath}")
        return None

# Process all 7 datasets
datasets_to_clean = [
    ("./data/raw/application_train.csv",    "application_train_clean.csv"),
    ("./data/raw/bureau.csv",               "bureau_clean.csv"),
    ("./data/raw/previous_application.csv", "previous_application_clean.csv"),
    ("./data/raw/installments_payments.csv","installments_payments_clean.csv"),
    ("./data/raw/POS_CASH_balance.csv",     "POS_CASH_balance_clean.csv"),
    ("./data/raw/credit_card_balance.csv",  "credit_card_balance_clean.csv"),
    ("./data/raw/Churn_Modelling.csv",      "Churn_Modelling_clean.csv"),
]

results = []
for raw_path, clean_name in datasets_to_clean:
    df_clean = clean_and_export(raw_path, clean_name)
    if df_clean is not None:
        results.append({"Dataset": clean_name, "Rows": df_clean.shape[0], "Cols": df_clean.shape[1]})

print("\n" + "=" * 55)
print("  EXPORT SUMMARY")
print("=" * 55)
summary_df = pd.DataFrame(results)
if not summary_df.empty:
    print(summary_df.to_string(index=False))
    print(f"\n  Total datasets exported: {len(results)}")
print("\n  ✅ All datasets ready for Power BI & MySQL import")
