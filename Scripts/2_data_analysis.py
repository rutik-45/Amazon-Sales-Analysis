# data_analysis.py
# -------------------------------------------------
# Loads the cleaned dataset, performs analysis,
# and generates + saves charts in Outputs/charts/
# -------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# File paths
CLEANED_DATA = r"E:\Amazon_Sales_Analysis_Project\Data\amazon_sales_cleaned.csv"
OUTPUT_DIR = r"E:\Amazon_Sales_Analysis_Project\Outputs\charts"

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(CLEANED_DATA, parse_dates=["date"])
print("Cleaned dataset loaded successfully!")
print(f"Shape: {df.shape}")

# ========== Sales Overview ==========
total_orders = df["order_id"].nunique()
total_qty = df["qty"].sum()
total_sales = df["amount"].sum()
avg_order_value = total_sales / total_orders

print("\n--- Sales Overview ---")
print(f"Total Orders        : {total_orders}")
print(f"Total Quantity Sold : {total_qty}")
print(f"Total Sales Amount  : {total_sales:,.2f} INR")
print(f"Average Order Value : {avg_order_value:.2f} INR")

# ========== Sales Trend Over Time ==========
df["year_month"] = pd.to_datetime(df["date"]).dt.to_period("M").dt.to_timestamp()
monthly_sales = df.groupby("year_month")["amount"].sum().reset_index()

plt.figure(figsize=(10,5))
sns.lineplot(data=monthly_sales, x="year_month", y="amount", marker="o")
plt.xticks(rotation=45)
plt.title("Monthly Sales Trend")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "monthly_sales.png"))
plt.close()

# ========== Product Category Analysis ==========
category_sales = df.groupby("category")["amount"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=category_sales.values, y=category_sales.index)
plt.title("Top 10 Categories by Sales")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_categories.png"))
plt.close()

# ========== Fulfilment Analysis ==========
fulfilment_counts = df["fulfilment"].value_counts()

plt.figure(figsize=(8,5))
sns.barplot(x=fulfilment_counts.index, y=fulfilment_counts.values)
plt.title("Fulfilment Methods Distribution")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "fulfilment_methods.png"))
plt.close()

# ========== Geographical Analysis ==========
state_sales = df.groupby("ship_state")["amount"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=state_sales.values, y=state_sales.index)
plt.title("Top 10 States by Sales")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_states.png"))
plt.close()

# ========== B2B vs Non-B2B Orders ==========
b2b_sales = df["b2b"].value_counts()

plt.figure(figsize=(5,5))
sns.barplot(x=b2b_sales.values, y=b2b_sales.index, palette=["#3C9D3F", "#FF5722"])
plt.title("B2B vs Non-B2B Orders")
plt.xlabel("Number of Orders")
plt.ylabel("B2B Flag")
plt.yticks([0,1], ["Non-B2B", "B2B"])
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "b2b_vs_nonb2b.png"))
plt.close()

# ========== Top 10 Cities by Sales ==========
city_sales = df.groupby("ship_city")["amount"].sum().nlargest(10)

plt.figure(figsize=(10,6))
sns.barplot(x=city_sales.values, y=city_sales.index, palette="viridis")
plt.title("Top 10 Cities by Sales")
plt.xlabel("Total Sales Amount")
plt.ylabel("City")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_cities.png"))
plt.close()

print("\nAnalysis completed. Charts saved in Outputs/charts/")
