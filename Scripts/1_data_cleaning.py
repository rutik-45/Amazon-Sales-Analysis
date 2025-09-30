# data_cleaning.py
# -------------------------------------------------
# Loads the raw dataset, cleans it exactly like notebook,
# and saves the cleaned version for analysis.
# -------------------------------------------------

import pandas as pd

# File paths
RAW_DATA = r"E:\Amazon_Sales_Analysis_Project\Data\Amazon_Sale_Report.csv"
CLEANED_DATA = r"E:\Amazon_Sales_Analysis_Project\Data\amazon_sales_cleaned.csv"

# Step 1: Load dataset
try:
    df = pd.read_csv(RAW_DATA, encoding="utf-8")
    print("Dataset loaded successfully with utf-8 encoding")
except:
    df = pd.read_csv(RAW_DATA, encoding="latin1")
    print("utf-8 failed, loaded with latin1 encoding instead")

print(f"Initial Shape: {df.shape}")

# Step 2: Drop useless columns (same as notebook)
df = df.drop(columns=["index", "New", "PendingS"], errors="ignore")

# Step 3: Convert Date column to datetime
df["date"] = pd.to_datetime(df["Date"], errors="coerce")

# Step 4: Convert Qty & Amount to numeric
df["qty"] = pd.to_numeric(df["Qty"], errors="coerce")
df["amount"] = pd.to_numeric(df["Amount"], errors="coerce")

# Step 5: Handle missing values (same as notebook)
df = df.dropna(subset=["date", "amount", "qty", "ship-city", "ship-state", "ship-country"])
print("Missing values handled successfully")
print(f"Remaining shape: {df.shape}")

# Step 6: Remove duplicates (same as notebook)
before = df.shape[0]
df = df.drop_duplicates()
after = df.shape[0]
print(f"Duplicates handled successfully")
print(f"Rows before: {before}, Rows after: {after}, Removed: {before - after}")

# Step 7: Save cleaned dataset
df.to_csv(CLEANED_DATA, index=False)
print(f"Cleaned dataset saved at: {CLEANED_DATA}")
print(f"Final Shape: {df.shape}")
