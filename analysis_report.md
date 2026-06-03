# Sales Data Analysis Report
**Week 3 Project — Introduction to Data Analysis: Working with Real Data**

---

## 1. Project Overview

This project analyzes a sales dataset (`sales_data.csv`) containing 50 transactions from January–February 2024. The goal is to uncover insights about total revenue, best-selling products, regional performance, and monthly trends using Python's pandas library.

**Tools Used:** Python 3, pandas  
**Dataset:** 50 rows × 7 columns (Date, Product, Quantity, Unit_Price, Customer_ID, Region, Total_Sales)

---

## 2. Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation
```bash
# 1. Clone the repository
git clone https://github.com/yourusername/week3-sales-analysis.git
cd week3-sales-analysis

# 2. Install required libraries
pip install -r requirements.txt

# 3. Run the analysis
python sales_analysis.py
```

### File Structure
```
week3-sales-analysis/
├── sales_analysis.py     # Main analysis script
├── sales_data.csv        # Dataset (50 transactions)
├── analysis_report.md    # This report
└── requirements.txt      # Python dependencies
```

---

## 3. Dataset Description

| Column       | Type    | Description                         |
|--------------|---------|-------------------------------------|
| Date         | string  | Transaction date (YYYY-MM-DD)       |
| Product      | string  | Product name (Laptop, Phone, etc.)  |
| Quantity     | float   | Units sold                          |
| Unit_Price   | float   | Price per unit (₹)                  |
| Customer_ID  | string  | Unique customer identifier          |
| Region       | string  | Sales region (North/South/East/West)|
| Total_Sales  | float   | Quantity × Unit_Price               |

---

## 4. Data Cleaning Steps

The dataset contained **2 missing values** that were handled as follows:

- **Missing Quantity (1 row):** Filled with the column median (5.0) — a robust measure unaffected by extreme values.
- **Missing Unit_Price (1 row):** Filled with the median price for that product category, ensuring consistency with market pricing.
- **Total_Sales recalculated** for affected rows after imputation.
- **0 duplicate rows** were found.

**Code approach:**
```python
# Fill missing Quantity with median
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())

# Fill missing Unit_Price with product-level median
df['Unit_Price'] = df.groupby('Product')['Unit_Price'].transform(
    lambda x: x.fillna(x.median())
)

# Recalculate Total_Sales
df['Total_Sales'] = df['Quantity'] * df['Unit_Price']
```

---

## 5. Analysis & Findings

### Metric 1: Total Revenue
| Statistic          | Value           |
|--------------------|-----------------|
| **Total Revenue**  | ₹6,506,225.00   |
| Average Order      | ₹132,780.10     |
| Highest Sale       | ₹373,932.00     |
| Lowest Sale        | ₹16,780.00      |

> **Insight:** The average order value of ₹1,32,780 is healthy, indicating a mid-to-high value product range.

---

### Metric 2: Product Performance (Best-Selling)
| Product    | Revenue (₹)    | Units Sold |
|------------|----------------|------------|
| **Laptop** | **2,364,416**  | **64**     |
| Phone      | 1,689,770      | 58         |
| Monitor    | 965,040        | 43         |
| Tablet     | 836,506        | 37         |
| Headphones | 650,493        | 48         |

> **Insight:** Laptops dominate both revenue and units sold, generating 36% of total revenue. Headphones lag despite moderate units — driven by lower unit price.

---

### Metric 3: Regional Performance
| Region   | Revenue (₹)  | Share  |
|----------|--------------|--------|
| **South**| 1,923,882    | 29.6%  |
| North    | 1,586,665    | 24.4%  |
| East     | 1,585,875    | 24.4%  |
| West     | 1,409,803    | 21.7%  |

> **Insight:** The South region leads in sales. All four regions are relatively balanced, with the West slightly underperforming — a potential area for growth.

---

### Metric 4: Monthly Sales Trend
| Month    | Revenue (₹) |
|----------|-------------|
| Jan 2024 | 3,826,825   |
| Feb 2024 | 2,679,400   |

> **Insight:** January revenue was significantly higher than February (43% more). This could reflect post-holiday sales momentum or fewer transaction days in the February slice of data.

---

## 6. Summary Statistics

| Statistic | Quantity | Unit_Price (₹) | Total_Sales (₹) |
|-----------|----------|----------------|-----------------|
| Count     | 49       | 50             | 49              |
| Mean      | 5.20     | 25,808         | 132,780         |
| Std Dev   | 2.32     | 11,473         | 95,377          |
| Min       | 1        | 4,195          | 16,780          |
| Median    | 5        | 24,800         | 107,800         |
| Max       | 9        | 45,023         | 373,932         |

---

## 7. Key Takeaways

1. **Laptops** are the star product — focus marketing and inventory on this category.
2. **South region** leads; investigate what's working there to replicate in the **West**.
3. **January** is the stronger sales month — plan promotions to boost February performance.
4. **Missing data** was minimal (2 cells out of 350 total values = 0.57%) — dataset quality is high.

---

*Generated by: sales_analysis.py | Dataset: sales_data.csv*
