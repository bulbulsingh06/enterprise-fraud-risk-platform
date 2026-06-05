"""
==============================================================
  Enterprise Financial Risk & Fraud Intelligence Platform
  Step 02 — Data Cleaning (7-Step Pipeline)
  Author: Bulbul Singh
  Environment: Google Colab / Python 3.x
==============================================================
"""

import pandas as pd
import numpy as np

# ── Load raw data ──────────────────────────────────────────
df = pd.read_csv("./data/raw/application_train.csv")
print("=" * 55)
print("  STEP 02: DATA CLEANING PIPELINE")
print("=" * 55)
print(f"  Raw data shape: {df.shape}")

# ══════════════════════════════════════════════════════════
# STEP 1 — DATA QUALITY ASSESSMENT
# ══════════════════════════════════════════════════════════
print("\n📋 STEP 1: DATA QUALITY ASSESSMENT")
print("-" * 55)
print(df.info())
print("\nDescriptive Statistics:")
print(df.describe())
print("\nMissing Values (Top 20):")
missing = df.isnull().sum().sort_values(ascending=False)
print(missing[missing > 0].head(20))

# ══════════════════════════════════════════════════════════
# STEP 2 — MISSING VALUE TREATMENT
# ══════════════════════════════════════════════════════════
print("\n📋 STEP 2: MISSING VALUE TREATMENT")
print("-" * 55)

# Numerical columns → fill with median
numerical_cols = ['AMT_ANNUITY', 'AMT_GOODS_PRICE', 'DAYS_EMPLOYED',
                  'CNT_FAM_MEMBERS', 'EXT_SOURCE_1', 'EXT_SOURCE_2', 'EXT_SOURCE_3']

for col in numerical_cols:
    if col in df.columns:
        median_val = df[col].median()
        missing_count = df[col].isnull().sum()
        df[col].fillna(median_val, inplace=True)
        print(f"  ✅ {col}: filled {missing_count} nulls with median ({median_val:.2f})")

# Categorical columns → fill with 'Unknown'
cat_cols = df.select_dtypes(include='object').columns.tolist()
for col in cat_cols:
    missing_count = df[col].isnull().sum()
    if missing_count > 0:
        df[col].fillna('Unknown', inplace=True)
        print(f"  ✅ {col}: filled {missing_count} nulls with 'Unknown'")

print(f"\n  Remaining nulls: {df.isnull().sum().sum()}")

# ══════════════════════════════════════════════════════════
# STEP 3 — DUPLICATE REMOVAL
# ══════════════════════════════════════════════════════════
print("\n📋 STEP 3: DUPLICATE REMOVAL")
print("-" * 55)
before = len(df)
dupe_count = df.duplicated().sum()
print(f"  Duplicates found: {dupe_count}")
df.drop_duplicates(inplace=True)
after = len(df)
print(f"  Records before: {before:,} | After: {after:,} | Removed: {before - after:,}")

# ══════════════════════════════════════════════════════════
# STEP 4 — COLUMN REDUCTION
# ══════════════════════════════════════════════════════════
print("\n📋 STEP 4: COLUMN REDUCTION")
print("-" * 55)
threshold = 0.40
before_cols = df.shape[1]
missing_ratio = df.isnull().mean()
cols_to_drop = missing_ratio[missing_ratio > threshold].index.tolist()
df.drop(columns=cols_to_drop, inplace=True)
after_cols = df.shape[1]
print(f"  Threshold       : >{threshold*100:.0f}% missing")
print(f"  Columns dropped : {before_cols - after_cols}")
print(f"  Dropped columns : {cols_to_drop}")
print(f"  Columns remaining: {after_cols}")

# ══════════════════════════════════════════════════════════
# STEP 5 — DATATYPE VALIDATION
# ══════════════════════════════════════════════════════════
print("\n📋 STEP 5: DATATYPE VALIDATION")
print("-" * 55)
type_corrections = {
    'SK_ID_CURR' : 'int64',
    'TARGET'     : 'int64',
    'AMT_CREDIT' : 'float64',
    'AMT_INCOME_TOTAL' : 'float64',
    'AMT_ANNUITY': 'float64',
    'DAYS_BIRTH' : 'int64',
}
for col, dtype in type_corrections.items():
    if col in df.columns:
        try:
            df[col] = df[col].astype(dtype)
            print(f"  ✅ {col}: converted to {dtype}")
        except Exception as e:
            print(f"  ⚠️  {col}: could not convert — {e}")

print("\n  Final dtypes:")
print(df.dtypes.value_counts())

# ══════════════════════════════════════════════════════════
# STEP 6 — IQR OUTLIER ANALYSIS
# ══════════════════════════════════════════════════════════
print("\n📋 STEP 6: IQR OUTLIER ANALYSIS")
print("-" * 55)

def detect_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    pct = len(outliers) / len(df) * 100
    print(f"  {column}:")
    print(f"    Q1={Q1:,.0f} | Q3={Q3:,.0f} | IQR={IQR:,.0f}")
    print(f"    Bounds: [{lower_bound:,.0f}, {upper_bound:,.0f}]")
    print(f"    Outliers: {len(outliers):,} ({pct:.2f}%)")
    print(f"    Decision: RETAINED — genuine high-value financial transactions")
    return outliers

financial_cols = ['AMT_INCOME_TOTAL', 'AMT_CREDIT', 'AMT_ANNUITY', 'AMT_GOODS_PRICE']
for col in financial_cols:
    if col in df.columns:
        detect_outliers_iqr(df, col)
        print()

# ══════════════════════════════════════════════════════════
# STEP 7 — EXPORT CLEANED DATA
# ══════════════════════════════════════════════════════════
print("\n📋 STEP 7: EXPORT CLEAN DATA")
print("-" * 55)
output_path = "./data/cleaned/application_train_clean.csv"
df.to_csv(output_path, index=False)
print(f"  ✅ Clean data exported to: {output_path}")
print(f"  Final shape: {df.shape}")

print("\n" + "=" * 55)
print("  ✅ DATA CLEANING PIPELINE COMPLETE")
print("=" * 55)
