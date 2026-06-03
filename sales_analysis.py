# ============================================================
# Week 3 Project: Sales Data Analysis
# Course: Introduction to Data Analysis - Working with Real Data
# ============================================================

import pandas as pd

# -------------------------------------------------------
# STEP 1: Load the Dataset
# -------------------------------------------------------
print("=" * 55)
print("  SALES DATA ANALYSIS REPORT")
print("=" * 55)

# Read CSV file into a pandas DataFrame
df = pd.read_csv('sales_data.csv')

print("\n📂 Dataset loaded successfully!")
print(f"   File: sales_data.csv")

# -------------------------------------------------------
# STEP 2: Explore the Data
# -------------------------------------------------------
print("\n--- DATASET OVERVIEW ---")

# Display first 5 rows to understand structure
print("\nFirst 5 rows of data:")
print(df.head())

# Check shape: number of rows and columns
print(f"\nShape: {df.shape[0]} rows × {df.shape[1]} columns")

# Check column names and data types
print("\nColumns and data types:")
print(df.dtypes)

# -------------------------------------------------------
# STEP 3: Handle Missing Values
# -------------------------------------------------------
print("\n--- MISSING VALUES ---")

# Count missing values per column
missing = df.isnull().sum()
print("\nMissing values per column:")
print(missing[missing > 0] if missing.sum() > 0 else "  No missing values found.")

# Fill missing Quantity with median (robust to outliers)
if df['Quantity'].isnull().sum() > 0:
    median_qty = df['Quantity'].median()
    df['Quantity'] = df['Quantity'].fillna(median_qty)
    print(f"\n  ✔ Filled missing Quantity with median: {median_qty}")

# Fill missing Unit_Price with median price of that product
if df['Unit_Price'].isnull().sum() > 0:
    df['Unit_Price'] = df.groupby('Product')['Unit_Price'].transform(
        lambda x: x.fillna(x.median())
    )
    print("  ✔ Filled missing Unit_Price with product median")

# Recalculate Total_Sales for rows where it was missing
df['Total_Sales'] = df['Quantity'] * df['Unit_Price']

# Remove any duplicate rows
before = len(df)
df = df.drop_duplicates()
dupes_removed = before - len(df)
print(f"  ✔ Duplicate rows removed: {dupes_removed}")
print(f"\n  ✔ Clean dataset: {len(df)} rows ready for analysis")

# -------------------------------------------------------
# STEP 4: Analyze Sales — Metric 1: Total Revenue
# -------------------------------------------------------
print("\n--- METRIC 1: TOTAL REVENUE ---")

total_revenue = df['Total_Sales'].sum()
print(f"\n  💰 Total Revenue: ₹{total_revenue:,.2f}")

avg_order_value = df['Total_Sales'].mean()
print(f"  📊 Average Order Value: ₹{avg_order_value:,.2f}")

max_sale = df['Total_Sales'].max()
min_sale = df['Total_Sales'].min()
print(f"  📈 Highest Single Sale: ₹{max_sale:,.2f}")
print(f"  📉 Lowest Single Sale:  ₹{min_sale:,.2f}")

# -------------------------------------------------------
# STEP 5: Analyze Sales — Metric 2: Best-Selling Product
# -------------------------------------------------------
print("\n--- METRIC 2: PRODUCT PERFORMANCE ---")

# Group by product and sum total sales
product_sales = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
best_product = product_sales.idxmax()
best_revenue = product_sales.max()

print(f"\n  🏆 Best-Selling Product: {best_product}")
print(f"     Revenue: ₹{best_revenue:,.2f}")

print("\n  Revenue by Product:")
for product, revenue in product_sales.items():
    bar = "█" * int(revenue / product_sales.max() * 20)
    print(f"  {product:<12} ₹{revenue:>12,.2f}  {bar}")

# Also check by quantity sold
product_qty = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print(f"\n  📦 Most Units Sold: {product_qty.idxmax()} ({int(product_qty.max())} units)")

# -------------------------------------------------------
# STEP 6: Analyze Sales — Metric 3: Regional Performance
# -------------------------------------------------------
print("\n--- METRIC 3: REGIONAL PERFORMANCE ---")

region_sales = df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
top_region = region_sales.idxmax()

print(f"\n  🌍 Top Region: {top_region}")
print("\n  Revenue by Region:")
for region, revenue in region_sales.items():
    bar = "█" * int(revenue / region_sales.max() * 20)
    print(f"  {region:<8} ₹{revenue:>12,.2f}  {bar}")

# -------------------------------------------------------
# STEP 7: Analyze Sales — Metric 4: Monthly Trend
# -------------------------------------------------------
print("\n--- METRIC 4: MONTHLY SALES TREND ---")

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Total_Sales'].sum()
print("\n  Monthly Revenue:")
for month, revenue in monthly_sales.items():
    print(f"  {str(month):<10} ₹{revenue:>12,.2f}")

# -------------------------------------------------------
# STEP 8: Summary Statistics
# -------------------------------------------------------
print("\n--- SUMMARY STATISTICS (Numerical Columns) ---")
print(df[['Quantity', 'Unit_Price', 'Total_Sales']].describe().round(2).to_string())

# -------------------------------------------------------
# STEP 9: Final Summary
# -------------------------------------------------------
print("\n" + "=" * 55)
print("  ANALYSIS COMPLETE")
print("=" * 55)
print("\n✅ Key Findings:")
print(f"   • Total Revenue:       ₹{total_revenue:,.2f}")
print(f"   • Best Product:        {best_product} (₹{best_revenue:,.2f})")
print(f"   • Top Region:          {top_region}")
print(f"   • Avg Order Value:     ₹{avg_order_value:,.2f}")
print(f"   • Total Transactions:  {len(df)}")
print("\n📄 See analysis_report.md for the full written report.")
