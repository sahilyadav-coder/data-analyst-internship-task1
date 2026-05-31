# 🧹 Task 1 – Data Cleaning and Preprocessing
**Data Analyst Internship | Elevate Labs**

---

## 📌 Objective
Clean and prepare a raw customer dataset containing nulls, duplicates, and inconsistent formats — making it ready for analysis or modelling.

---

## 📁 Files in This Repository

| File | Description |
|------|-------------|
| `raw_customer_data.csv` | Original messy dataset (27 rows, 9 columns) |
| `data_cleaning.py` | Full Python cleaning script (step-by-step) |
| `cleaned_customer_data.csv` | Final cleaned dataset (25 rows, 9 columns) |
| `README.md` | This file |

---

## 🛠 Tools Used
- **Python 3.12**
- **Pandas** – data manipulation
- **NumPy** – numerical operations

---

## 🔍 Dataset Overview (Raw)
- **Source:** Synthetic Customer Purchase Data
- **Rows:** 27 | **Columns:** 9
- **Issues found:** Missing values, duplicates, inconsistent text (gender/country), mixed date formats, wrong data types

---

## 🧼 Cleaning Steps Performed

### Step 1 – Column Rename
All column headers converted to **lowercase with underscores** (snake_case):
- `Full Name` → `full_name`
- `Date of Purchase` → `date_of_purchase`
- `AGE` → `age`, etc.

### Step 2 – Remove Duplicates
Used `drop_duplicates()` to remove **2 duplicate rows** (CustomerID 1 and 14 each appeared twice).

### Step 3 – Standardize Text Values
**Gender** — normalized all variants:
- `female`, `f`, `FEMALE` → `Female`
- `male`, `m`, `MALE` → `Male`
- Unrecognized entries → `Unknown`

**Country** — applied `.str.title()` and mapped abbreviations:
- `"india"` → `"India"`, `"CANADA"` → `"Canada"`
- `"USA"` / `"usa"` → `"United States"`
- `"UK"` → `"United Kingdom"`

### Step 4 – Handle Missing Values
| Column | Nulls | Strategy |
|--------|-------|----------|
| `age` | 2 (`N/A` strings) | Converted to NaN, filled with **median** |
| `loyalty_score` | 3 | Filled with column **mean** (7.6) |
| `gender` | 2 | Set to `"Unknown"` |

### Step 5 – Standardize Date Format
Mixed date formats unified to `dd-mm-yyyy`:
- `2024-01-15` ✅
- `15-01-2024` ✅
- `2024/01/20` ✅
All parsed with `pd.to_datetime(format='mixed', dayfirst=True)`.

### Step 6 – Fix Data Types
| Column | Before | After |
|--------|--------|-------|
| `age` | float64 | **int64** |
| `customerid` | int64 | int64 ✅ |
| `purchase_amount` | float64 | float64 ✅ |
| `loyalty_score` | float64 | float64 ✅ |

### Step 7 – Outlier Detection
Applied **IQR method** on `purchase_amount`:
- Acceptable range: `-121.62` to `617.38`
- ✅ No outliers found

---

## 📊 Before vs After

| Metric | Raw | Cleaned |
|--------|-----|---------|
| Rows | 27 | **25** |
| Duplicates | 2 | 0 |
| Missing values | 9 | 0 |
| Gender variants | 5+ | 3 (Female/Male/Unknown) |
| Date formats | 3 mixed | 1 (dd-mm-yyyy) |
| Column names | Mixed case | Uniform snake_case |

---

## ▶️ How to Run

```bash
# Install dependencies
pip install pandas

# Run the cleaning script
python data_cleaning.py
```

Output: `cleaned_customer_data.csv` in the same directory.

---

## 💡 Interview Q&A (Task 1 Related)

**1. What are missing values and how do you handle them?**
Missing values are null/NaN entries. Handle by: dropping rows (`dropna()`), filling with mean/median/mode (`fillna()`), or using forward/backward fill for time series.

**2. How do you treat duplicate records?**
Use `df.drop_duplicates()` in Pandas. You can specify `subset=` to check specific columns and `keep='first'` or `keep='last'` to decide which row to retain.

**3. Difference between `dropna()` and `fillna()`?**
`dropna()` removes rows/columns with nulls entirely. `fillna()` replaces nulls with a given value (mean, median, 0, etc.). Use `fillna()` when you can't afford to lose data.

**4. What is outlier treatment and why is it important?**
Outliers are extreme values far from the rest. They skew statistics and model performance. Common detection: IQR method, Z-score. Treatment: cap values (Winsorizing), remove rows, or transform.

**5. Explain the process of standardizing data.**
Standardization means making data consistent — uniform casing, common units, fixed date formats, normalized text categories (e.g., "male"/"M"/"MALE" → "Male").

**6. How do you handle inconsistent date formats?**
Use `pd.to_datetime(format='mixed', dayfirst=True)` to parse mixed formats, then `.dt.strftime('%d-%m-%Y')` to output a single consistent format.

**7. What are common data cleaning challenges?**
Missing values, duplicates, inconsistent casing/spelling, wrong data types, mixed date formats, outliers, extra whitespace, and encoding issues.

**8. How can you check data quality?**
Use `df.info()`, `df.describe()`, `df.isnull().sum()`, `df.duplicated().sum()`, `df['col'].unique()`, and `df['col'].value_counts()`.
