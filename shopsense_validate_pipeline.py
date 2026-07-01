"""
RetailPulse Notebook Validation Script
Runs the full data pipeline (all sections except DB export) and verifies outputs.
"""

import warnings
warnings.filterwarnings('ignore')

import sys
import os

print("=" * 60)
print("RetailPulse: Consumer Intelligence Platform")
print("Notebook Logic Validation Script")
print("=" * 60)

# ── Imports ────────────────────────────────────────────────────────────────────
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for validation
import matplotlib.pyplot as plt
import seaborn as sns

print(f"\n[✓] Libraries loaded successfully")
print(f"    pandas    {pd.__version__}")
print(f"    numpy     {np.__version__}")
print(f"    seaborn   {sns.__version__}")

# ── Section 2: Load Data ───────────────────────────────────────────────────────
DATA_PATH = 'data/customer_shopping_behavior.csv'
raw_df = pd.read_csv(DATA_PATH)
assert raw_df.shape == (3900, 18), f"Unexpected shape: {raw_df.shape}"
print(f"\n[✓] Data loaded: {raw_df.shape[0]:,} rows × {raw_df.shape[1]} columns")

# ── Section 3: Data Cleaning ───────────────────────────────────────────────────
df = raw_df.copy()

# Step 3.1: Column names
df.columns = (
    df.columns
    .str.lower()
    .str.strip()
    .str.replace(r'[^a-z0-9]+', '_', regex=True)
    .str.strip('_')
)
df = df.rename(columns={'purchase_amount_usd': 'purchase_amount'})
assert 'purchase_amount' in df.columns, "Rename failed"
print(f"\n[✓] Column names normalised")

# Step 3.2: Null imputation
before_nulls = df['review_rating'].isnull().sum()
df['review_rating'] = df.groupby('category')['review_rating'].transform(
    lambda x: x.fillna(x.median())
)
after_nulls = df['review_rating'].isnull().sum()
assert after_nulls == 0, f"Still {after_nulls} nulls in review_rating"
print(f"[✓] Null imputation: {before_nulls} → {after_nulls} missing in review_rating")

# Step 3.3: Drop redundant column
assert (df['discount_applied'] == df['promo_code_used']).all(), "Columns not identical!"
df = df.drop(columns=['promo_code_used'])
assert 'promo_code_used' not in df.columns
print(f"[✓] Redundant column 'promo_code_used' dropped")

# Step 3.4: Range validation
numeric_ranges = {
    'age':                (18, 100),
    'purchase_amount':    (0, 10000),
    'review_rating':      (1.0, 5.0),
    'previous_purchases': (0, 200),
}
for col, (lo, hi) in numeric_ranges.items():
    out = df[(df[col] < lo) | (df[col] > hi)].shape[0]
    assert out == 0, f"{col}: {out} values out of range [{lo}, {hi}]"
print(f"[✓] All numeric columns within valid ranges")

# Step 3.5: String standardisation
string_cols = df.select_dtypes(include='object').columns
for col in string_cols:
    df[col] = df[col].str.strip().str.title()
print(f"[✓] String columns standardised")

assert df.isnull().sum().sum() == 0, "Unexpected nulls after cleaning!"
print(f"[✓] Zero null values after cleaning")

# ── Section 4: Feature Engineering ────────────────────────────────────────────
# 4.1 Age group (fixed bins)
age_bins   = [17, 30, 45, 60, 100]
age_labels = ['Gen Z & Young Millennials (18-30)', 'Core Millennials (31-45)',
              'Gen X (46-60)', 'Baby Boomers & Seniors (60+)']
df['age_group'] = pd.cut(df['age'], bins=age_bins, labels=age_labels, right=True)
short_age_map = {
    'Gen Z & Young Millennials (18-30)': 'Gen Z/Millennials',
    'Core Millennials (31-45)':          'Millennials',
    'Gen X (46-60)':                     'Gen X',
    'Baby Boomers & Seniors (60+)':      'Boomers+',
}
df['age_group_short'] = df['age_group'].map(short_age_map)
assert df['age_group'].isnull().sum() == 0
print(f"\n[✓] Feature: age_group — {df['age_group_short'].value_counts().to_dict()}")

# 4.2 Purchase interval
frequency_to_days = {
    'Weekly': 7, 'Fortnightly': 14, 'Bi-Weekly': 14,
    'Monthly': 30, 'Every 3 Months': 90, 'Quarterly': 90, 'Annually': 365,
}
df['purchase_interval_days'] = df['frequency_of_purchases'].map(frequency_to_days)
df['estimated_annual_orders'] = (365 / df['purchase_interval_days']).round(1)
assert df['purchase_interval_days'].isnull().sum() == 0
print(f"[✓] Feature: purchase_interval_days — {df['purchase_interval_days'].value_counts().to_dict()}")

# 4.3 Loyalty tier
def assign_loyalty_tier(n):
    if n <= 1:   return 'New'
    elif n <= 10: return 'Returning'
    else:         return 'Loyal'

df['loyalty_tier'] = df['previous_purchases'].apply(assign_loyalty_tier)
assert set(df['loyalty_tier'].unique()) == {'New', 'Returning', 'Loyal'}
print(f"[✓] Feature: loyalty_tier — {df['loyalty_tier'].value_counts().to_dict()}")

# 4.4 Spend tier
p33 = df['purchase_amount'].quantile(0.33)
p67 = df['purchase_amount'].quantile(0.67)
def assign_spend_tier(amount):
    if amount <= p33:   return 'Budget'
    elif amount <= p67: return 'Mid-range'
    else:               return 'Premium'

df['spend_tier'] = df['purchase_amount'].apply(assign_spend_tier)
assert set(df['spend_tier'].unique()) == {'Budget', 'Mid-range', 'Premium'}
print(f"[✓] Feature: spend_tier (boundaries: Budget≤${p33:.0f}, Mid≤${p67:.0f}, Premium>${p67:.0f})")

# 4.5 Discount flag
df['is_discount_user'] = df['discount_applied'].str.upper() == 'YES'
print(f"[✓] Feature: is_discount_user — {df['is_discount_user'].sum()} discount users")

print(f"\n[✓] Final dataset: {df.shape[0]:,} rows × {df.shape[1]} columns")

# ── Section 5: EDA Checks ──────────────────────────────────────────────────────
total_revenue   = df['purchase_amount'].sum()
avg_order_value = df['purchase_amount'].mean()
avg_rating      = df['review_rating'].mean()
sub_rate        = (df['subscription_status'].str.upper() == 'YES').mean() * 100

print(f"\n[✓] KPI Validation:")
print(f"    Total Revenue:     ${total_revenue:,.2f}")
print(f"    Avg Order Value:   ${avg_order_value:.2f}")
print(f"    Avg Rating:        {avg_rating:.2f}/5.00")
print(f"    Subscription Rate: {sub_rate:.1f}%")
print(f"    Loyal Customers:   {(df['loyalty_tier']=='Loyal').sum()} ({(df['loyalty_tier']=='Loyal').mean()*100:.1f}%)")

# ── Save cleaned dataset for SQL validation ────────────────────────────────────
export_cols = [c for c in df.columns if c not in ['age_group', 'age_group_short', 'is_discount_user']]
df[export_cols].to_csv('data/customer_shopping_behavior_clean.csv', index=False)
print(f"\n[✓] Cleaned dataset saved → data/customer_shopping_behavior_clean.csv")

print("\n" + "=" * 60)
print("ALL VALIDATION CHECKS PASSED ✓")
print("Notebook logic is verified and working correctly.")
print("=" * 60)
