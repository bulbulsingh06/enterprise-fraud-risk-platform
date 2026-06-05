"""
==============================================================
  Enterprise Financial Risk & Fraud Intelligence Platform
  Step 03 — Outlier Analysis & Visualization
  Author: Bulbul Singh
  Environment: Google Colab / Python 3.x
==============================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

os.makedirs("./assets/eda_plots/", exist_ok=True)

# ── Load cleaned data ──────────────────────────────────────
df = pd.read_csv("./data/cleaned/application_train_clean.csv")
print("=" * 55)
print("  STEP 03: OUTLIER ANALYSIS & VISUALIZATION")
print("=" * 55)

financial_cols = ['AMT_INCOME_TOTAL', 'AMT_CREDIT', 'AMT_ANNUITY', 'AMT_GOODS_PRICE']
existing_cols  = [c for c in financial_cols if c in df.columns]

# ── 1. Boxplots ────────────────────────────────────────────
print("\n📊 Generating boxplots...")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Outlier Analysis — Financial Amount Columns (IQR Method)",
             fontsize=16, fontweight='bold', y=1.01)

colors = ['#00C9A7', '#4A90D9', '#F39C12', '#9B59B6']

for i, (col, ax) in enumerate(zip(existing_cols, axes.flatten())):
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    n_outliers = ((df[col] < lower) | (df[col] > upper)).sum()

    bp = ax.boxplot(df[col].dropna(), patch_artist=True,
                    boxprops=dict(facecolor=colors[i], alpha=0.7),
                    medianprops=dict(color='white', linewidth=2),
                    flierprops=dict(marker='o', markerfacecolor='red',
                                    markersize=2, alpha=0.3))
    ax.set_title(f"{col}\nOutliers: {n_outliers:,} ({n_outliers/len(df)*100:.1f}%)",
                 fontsize=11, fontweight='bold')
    ax.set_ylabel("Amount (₹)")
    ax.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M' if x >= 1e6 else f'₹{x/1e3:.0f}K'))
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.set_facecolor('#F8FAFC')

plt.tight_layout()
plt.savefig("./assets/eda_plots/outlier_boxplots.png", dpi=150, bbox_inches='tight')
plt.show()
print("  ✅ Boxplots saved")

# ── 2. Distribution plots (before/after IQR filter) ───────
print("\n📊 Generating distribution plots...")
fig, axes = plt.subplots(len(existing_cols), 2, figsize=(16, 4 * len(existing_cols)))
fig.suptitle("Distribution — All Records vs IQR-Filtered Records",
             fontsize=14, fontweight='bold')

for i, col in enumerate(existing_cols):
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    filtered = df[(df[col] >= Q1 - 1.5*IQR) & (df[col] <= Q3 + 1.5*IQR)][col]

    axes[i, 0].hist(df[col].dropna(), bins=80, color='#4A90D9', alpha=0.75, edgecolor='white')
    axes[i, 0].set_title(f"{col} — All Records", fontweight='bold')
    axes[i, 0].set_xlabel("Amount"); axes[i, 0].set_ylabel("Frequency")

    axes[i, 1].hist(filtered, bins=80, color='#00C9A7', alpha=0.75, edgecolor='white')
    axes[i, 1].set_title(f"{col} — IQR Filtered", fontweight='bold')
    axes[i, 1].set_xlabel("Amount"); axes[i, 1].set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("./assets/eda_plots/distribution_plots.png", dpi=150, bbox_inches='tight')
plt.show()
print("  ✅ Distribution plots saved")

# ── 3. Fraud vs Non-Fraud comparison ──────────────────────
if 'TARGET' in df.columns:
    print("\n📊 Generating fraud analysis chart...")
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Fraud vs Non-Fraud Analysis", fontsize=14, fontweight='bold')

    # Pie chart
    counts = df['TARGET'].value_counts()
    labels = ['Non-Fraud (0)', 'Fraud (1)']
    colors_pie = ['#00C9A7', '#E74C3C']
    axes[0].pie(counts, labels=labels, colors=colors_pie, autopct='%1.2f%%',
                startangle=90, textprops={'fontsize': 12})
    axes[0].set_title("Default Rate Distribution", fontweight='bold')

    # AMT_CREDIT by TARGET
    axes[1].boxplot([df[df['TARGET']==0]['AMT_CREDIT'].dropna(),
                     df[df['TARGET']==1]['AMT_CREDIT'].dropna()],
                    labels=['Non-Fraud', 'Fraud'],
                    patch_artist=True,
                    boxprops=dict(facecolor='#4A90D9', alpha=0.7))
    axes[1].set_title("Credit Amount — Fraud vs Non-Fraud", fontweight='bold')
    axes[1].set_ylabel("AMT_CREDIT (₹)")
    axes[1].grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig("./assets/eda_plots/fraud_analysis.png", dpi=150, bbox_inches='tight')
    plt.show()
    print("  ✅ Fraud analysis chart saved")

print("\n" + "=" * 55)
print("  ✅ OUTLIER ANALYSIS COMPLETE")
print(f"  All plots saved to: ./assets/eda_plots/")
print("=" * 55)
