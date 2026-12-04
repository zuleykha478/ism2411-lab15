"""
ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
Author: Zuleykha Jafarzade
Run command: python3 aggregate.py

SELF-ASSESSMENT:
1. Looking at the four charts for 10 seconds, a first-time viewer can immediately spot the top region,
   monthly pattern, typical order size, and category revenue from the titles, axis labels, and chart
   types—and any chart whose finding isn't obvious at a glance would need a clearer title, more specific
   axis labels, or a better-matched chart type.
2. Context sentences for the three required charts:
   - Q1 (Region): The South region drove the highest total revenue, well above the average across regions.
   - Q2 (Monthly trend): Peak month revenue exceeded the monthly average by a clear percentage shown in the console output.
   - Q3 (Order distribution): Because order revenue is right-skewed with high-value outliers pulling up the mean, the median better represents a typical order.
3. The most important part of this capstone dress rehearsal is keeping file paths clean (saving PNGs into charts/ before plt.show()) and turning raw numbers into clear business takeaways.
"""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load cleaned dataset and prepare helper columns
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
if "revenue" not in df.columns:
    df["revenue"] = df["unit_price"] * df["quantity_sold"]
df["month"] = df["order_date"].dt.month

# ---------------------------------------------------------------------------
# Exercise 1 (Q1): Revenue by region — bar chart saved to charts/q1_revenue_by_region.png
# ---------------------------------------------------------------------------
q1_region = (
    df.groupby("region")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
top_region = q1_region.iloc[0]["region"]
top_region_rev = q1_region.iloc[0]["revenue"]
print(f"Q1 Top Region: {top_region} with ${top_region_rev:,.2f}")
print(f"Q1 Statement: {top_region} generated the highest revenue at ${top_region_rev:,.2f}.")

plt.figure(figsize=(8, 5))
plt.bar(q1_region["region"], q1_region["revenue"], color="#2563eb")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------------------------
# Exercise 2 (Q2): Monthly revenue trend — line chart with markers saved to charts/q2_monthly_trend.png
# ---------------------------------------------------------------------------
q2_monthly = df.groupby("month")["revenue"].sum().reset_index()
monthly_avg = q2_monthly["revenue"].mean()
peak_row = q2_monthly.loc[q2_monthly["revenue"].idxmax()]
peak_month = int(peak_row["month"])
peak_rev = peak_row["revenue"]
pct_above_avg = ((peak_rev - monthly_avg) / monthly_avg) * 100
print(f"Q2 Peak Month: Month {peak_month} (${peak_rev:,.2f}), which is {pct_above_avg:.1f}% above the monthly average (${monthly_avg:,.2f}).")

plt.figure(figsize=(9, 5))
plt.plot(q2_monthly["month"], q2_monthly["revenue"], marker="o", color="#059669", linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------------------------
# Exercise 3 (Q3): Order size distribution — histogram saved to charts/q3_order_distribution.png
# ---------------------------------------------------------------------------
median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
skew_label = "right-skewed" if mean_order > median_order else ("left-skewed" if mean_order < median_order else "approximately symmetric")
print(f"Q3 Median Order Size: ${median_order:,.2f} | Mean Order Size: ${mean_order:,.2f}")
print(f"Q3 Distribution: The order size distribution is {skew_label}, so the median is more resistant to high-value outliers than the mean.")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#d97706", edgecolor="black", alpha=0.85)
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------------------------
# Exercise 4 (Q4): Custom business question — Revenue by product category (bar chart)
# Chart justification: A bar chart is best for comparing total revenue across discrete product categories.
# ---------------------------------------------------------------------------
q4_category = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
plt.figure(figsize=(8, 5))
plt.bar(q4_category["product_category"], q4_category["revenue"], color="#7c3aed")
plt.title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------------------------
# Exercise 5: Seaborn equivalent for Q1 revenue by region
# Observation: Seaborn's barplot uses clean default styling and DataFrame column names directly with less boilerplate.
# ---------------------------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.barplot(data=q1_region, x="region", y="revenue", color="#0284c7")
plt.title("Seaborn: Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.close()

# ---------------------------------------------------------------------------
# Exercise 6: Multiple aggregations (.agg()) per region
# ---------------------------------------------------------------------------
q6_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
).reset_index()
q6_summary["avg_order_value"] = q6_summary["total_revenue"] / q6_summary["order_count"]
print("\n=== Exercise 6: Region Summary (.agg) ===")
print(q6_summary)

most_orders_region = q6_summary.loc[q6_summary["order_count"].idxmax(), "region"]
highest_aov_region = q6_summary.loc[q6_summary["avg_order_value"].idxmax(), "region"]
# Note: Most orders = highest order_count; Highest average order value = highest total_revenue / order_count.
print(f"Most orders: {most_orders_region} | Highest average order value: {highest_aov_region}")

# ---------------------------------------------------------------------------
# Exercise 7: Script section summary
# ---------------------------------------------------------------------------
print("\nCompleted Exercises 1-7 and generated all 4 PNG charts in charts/.")
