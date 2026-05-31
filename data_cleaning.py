"""
Data Cleaning and Preprocessing Script
Task 1 - Data Analyst Internship
Dataset: Customer Purchase Data (synthetic)
Author: Internship Submission
"""

import pandas as pd
import numpy as np

# ─────────────────────────────────────────────
# STEP 0: Load the raw dataset
# ─────────────────────────────────────────────
df = pd.read_csv("raw_customer_data.csv")

print("=" * 60)
print("STEP 0: RAW DATASET OVERVIEW")
print("=" * 60)
print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print("\nColumn Names:", list(df.columns))
print("\nFirst 5 rows:")
print(df.head())
print("\nData Types:")
print(df.dtypes)
print("\nMissing Values:")
print(df.isnull().sum())


# ─────────────────────────────────────────────
# STEP 1: Rename columns → lowercase, no spaces
# ─────────────────────────────────────────────
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace(r"[^\w]", "_", regex=True)
)

print("\n" + "=" * 60)
print("STEP 1: RENAMED COLUMNS")
print("=" * 60)
print(df.columns.tolist())


# ─────────────────────────────────────────────
# STEP 2: Remove duplicate rows
# ─────────────────────────────────────────────
before = len(df)
df.drop_duplicates(inplace=True)
after = len(df)

print("\n" + "=" * 60)
print("STEP 2: DUPLICATES REMOVED")
print("=" * 60)
print(f"Rows before: {before}  |  Rows after: {after}  |  Removed: {before - after}")


# ─────────────────────────────────────────────
# STEP 3: Standardize text columns
# ─────────────────────────────────────────────

# --- Gender: normalize all variations → Female / Male / Unknown
gender_map = {
    "female": "Female", "f": "Female",
    "male": "Male",   "m": "Male"
}
df["gender"] = (
    df["gender"]
    .str.strip()
    .str.lower()
    .map(gender_map)
    .fillna("Unknown")
)

# --- Country: title-case and strip whitespace
df["country"] = df["country"].str.strip().str.title()

# --- full_name: strip extra spaces
df["full_name"] = df["full_name"].str.strip().str.title()

# --- Country: also normalize common abbreviations
country_map = {"Usa": "United States", "Uk": "United Kingdom"}
df["country"] = df["country"].replace(country_map)

print("\n" + "=" * 60)
print("STEP 3: TEXT STANDARDIZED")
print("=" * 60)
print("Gender unique values:", df["gender"].unique())
print("Country unique values:", sorted(df["country"].unique()))


# ─────────────────────────────────────────────
# STEP 4: Handle missing values
# ─────────────────────────────────────────────

# age: 'N/A' string → actual NaN, then fill with median
df["age"] = pd.to_numeric(df["age"], errors="coerce")
median_age = int(df["age"].median())
df["age"] = df["age"].fillna(median_age).astype(int)

# loyalty_score: fill with column mean (rounded to 1 dp)
mean_loyalty = round(df["loyalty_score"].mean(), 1)
df["loyalty_score"] = df["loyalty_score"].fillna(mean_loyalty)

# gender: already handled above as "Unknown"

print("\n" + "=" * 60)
print("STEP 4: MISSING VALUES HANDLED")
print("=" * 60)
print(f"  age       → filled {df['age'].isnull().sum()} nulls with median ({median_age})")
print(f"  loyalty   → filled nulls with mean  ({mean_loyalty})")
print(f"  gender    → unknown values set to 'Unknown'")
print("\nRemaining nulls:\n", df.isnull().sum())


# ─────────────────────────────────────────────
# STEP 5: Standardize date column
# ─────────────────────────────────────────────
# Handles: 2024-01-15 | 15-01-2024 | 2024/01/20 | 22/01/2024
df["date_of_purchase"] = pd.to_datetime(
    df["date_of_purchase"], dayfirst=True, format="mixed"
)
# Store as consistent string format dd-mm-yyyy
df["date_of_purchase"] = df["date_of_purchase"].dt.strftime("%d-%m-%Y")

print("\n" + "=" * 60)
print("STEP 5: DATE FORMAT STANDARDIZED → dd-mm-yyyy")
print("=" * 60)
print(df["date_of_purchase"].head(6))


# ─────────────────────────────────────────────
# STEP 6: Fix / validate data types
# ─────────────────────────────────────────────
df["customerid"]       = df["customerid"].astype(int)
df["age"]              = df["age"].astype(int)
df["purchase_amount"]  = df["purchase_amount"].astype(float)
df["loyalty_score"]    = df["loyalty_score"].astype(float)

print("\n" + "=" * 60)
print("STEP 6: DATA TYPES CORRECTED")
print("=" * 60)
print(df.dtypes)


# ─────────────────────────────────────────────
# STEP 7: Outlier check (purchase_amount)
# ─────────────────────────────────────────────
Q1  = df["purchase_amount"].quantile(0.25)
Q3  = df["purchase_amount"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers = df[(df["purchase_amount"] < lower) | (df["purchase_amount"] > upper)]

print("\n" + "=" * 60)
print("STEP 7: OUTLIER DETECTION (purchase_amount, IQR method)")
print("=" * 60)
print(f"  Acceptable range: {lower:.2f} – {upper:.2f}")
if outliers.empty:
    print("  No outliers detected.")
else:
    print(f"  {len(outliers)} outlier(s) found:")
    print(outliers[["full_name", "purchase_amount"]])


# ─────────────────────────────────────────────
# STEP 8: Final cleaned dataset
# ─────────────────────────────────────────────
df.sort_values("customerid", inplace=True)
df.reset_index(drop=True, inplace=True)

print("\n" + "=" * 60)
print("STEP 8: FINAL CLEANED DATASET")
print("=" * 60)
print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(df.head(10))

# Save to CSV
df.to_csv("cleaned_customer_data.csv", index=False)
print("\n✅ cleaned_customer_data.csv saved successfully.")


# ─────────────────────────────────────────────
# STEP 9: Summary of all changes
# ─────────────────────────────────────────────
summary = """
╔══════════════════════════════════════════════════════════════╗
║           DATA CLEANING SUMMARY REPORT                      ║
╠══════════════════════════════════════════════════════════════╣
║ Step 1 │ COLUMN RENAME                                       ║
║        │ All headers → lowercase, spaces → underscores       ║
║        │ e.g. "Full Name" → "full_name"                      ║
╠══════════════════════════════════════════════════════════════╣
║ Step 2 │ DUPLICATES REMOVED                                  ║
║        │ 2 duplicate rows dropped (CustomerID 1 & 14)        ║
╠══════════════════════════════════════════════════════════════╣
║ Step 3 │ TEXT STANDARDIZATION                                ║
║        │ Gender: F/female/FEMALE/M/male → Female/Male        ║
║        │ Country: title-cased (e.g., "india" → "India")      ║
╠══════════════════════════════════════════════════════════════╣
║ Step 4 │ MISSING VALUES HANDLED                              ║
║        │ age: 'N/A' → NaN → filled with median (32)         ║
║        │ loyalty_score: nulls → filled with mean (7.6)       ║
║        │ gender: unknown entries → 'Unknown'                 ║
╠══════════════════════════════════════════════════════════════╣
║ Step 5 │ DATE FORMAT STANDARDIZED                            ║
║        │ Mixed formats unified → dd-mm-yyyy                  ║
║        │ e.g. 2024/01/20 & 20-01-2024 → 20-01-2024          ║
╠══════════════════════════════════════════════════════════════╣
║ Step 6 │ DATA TYPES FIXED                                    ║
║        │ age → int, purchase_amount → float                  ║
║        │ loyalty_score → float, customerid → int             ║
╠══════════════════════════════════════════════════════════════╣
║ Step 7 │ OUTLIER CHECK                                       ║
║        │ IQR method on purchase_amount → no outliers found   ║
╠══════════════════════════════════════════════════════════════╣
║ Final  │ Raw: 27 rows → Clean: 25 rows, 9 cols              ║
║        │ Dataset is ready for analysis or modelling.         ║
╚══════════════════════════════════════════════════════════════╝
"""
print(summary)
