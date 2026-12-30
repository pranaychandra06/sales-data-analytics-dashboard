
from pathlib import Path

import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(BASE_DIR / "data" / "sales_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.drop_duplicates().dropna()

sns.set_theme(style="whitegrid")

total_revenue = df["Revenue"].sum()
total_profit = df["Profit"].sum()
average_revenue = df["Revenue"].mean()
total_orders = df["Order_ID"].nunique()
average_rating = df["Customer_Rating"].mean()

category_sales = df.groupby("Category")["Revenue"].sum()
city_sales = df.groupby("City")["Revenue"].sum()

monthly_sales = (
    df.set_index("Date")["Revenue"]
    .resample("MS")
    .sum()
)

df.describe().to_csv(
    OUTPUT_DIR / "statistical_summary.csv"
)

# BAR CHART

fig, ax = plt.subplots(figsize=(10, 6))

category_sales.sort_values().plot(
    kind="barh",
    color="#2563eb",
    ax=ax
)

ax.set_title("Revenue by Product Category")
ax.set_xlabel("Revenue (INR)")
ax.set_ylabel("Category")

fig.tight_layout()
fig.savefig(OUTPUT_DIR / "bar_chart.png", dpi=200)
plt.close(fig)

# SCATTER PLOT

fig, ax = plt.subplots(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Revenue",
    y="Profit",
    hue="Category",
    alpha=0.65,
    ax=ax
)

ax.set_title("Revenue vs Profit")

fig.tight_layout()
fig.savefig(OUTPUT_DIR / "scatter_plot.png", dpi=200)
plt.close(fig)

# CORRELATION HEATMAP

numeric_columns = [
    "Quantity",
    "Unit_Price",
    "Discount",
    "Revenue",
    "Profit",
    "Customer_Rating"
]

correlation = df[numeric_columns].corr()

fig, ax = plt.subplots(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    ax=ax
)

ax.set_title("Sales Correlation Heatmap")

fig.tight_layout()
fig.savefig(OUTPUT_DIR / "heatmap.png", dpi=200)
plt.close(fig)

# MONTHLY REVENUE

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2.5,
    color="#2563eb"
)

ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (INR)")

fig.autofmt_xdate()
fig.tight_layout()

fig.savefig(OUTPUT_DIR / "monthly_revenue.png", dpi=200)
plt.close(fig)

# CITY REVENUE

fig, ax = plt.subplots(figsize=(10, 6))

city_sales.sort_values(ascending=False).plot(
    kind="bar",
    color="#0d9488",
    ax=ax
)

ax.set_title("City-wise Revenue")
ax.set_ylabel("Revenue (INR)")

fig.tight_layout()
fig.savefig(OUTPUT_DIR / "city_revenue.png", dpi=200)
plt.close(fig)

# INSIGHTS

insights = f"""
SALES DATA ANALYSIS REPORT
==========================

Dataset: Synthetic Sales Data

Total Orders: {total_orders:,}
Total Revenue: INR {total_revenue:,.2f}
Total Profit: INR {total_profit:,.2f}
Average Order Revenue: INR {average_revenue:,.2f}
Average Rating: {average_rating:.2f}/5

KEY OBSERVATIONS

1. Highest revenue category:
   {category_sales.idxmax()}

2. Lowest revenue category:
   {category_sales.idxmin()}

3. Highest revenue city:
   {city_sales.idxmax()}

4. Best performing month:
   {monthly_sales.idxmax().strftime('%B %Y')}

5. Revenue-Profit correlation:
   {correlation.loc['Revenue', 'Profit']:.2f}

6. Overall profit margin:
   {(total_profit / total_revenue) * 100:.2f}%

CONCLUSION

The analysis identifies sales patterns,
category performance, regional performance,
and relationships between numerical variables.

These findings describe synthetic data,
not actual business performance.
"""

(OUTPUT_DIR / "insights.txt").write_text(
    insights,
    encoding="utf-8"
)

print(insights)
print("All charts and reports saved successfully!")
