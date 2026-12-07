import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Q1: Which region generates the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 6))
# Exercise 5: Seaborn version of Q1
# Seaborn provides a cleaner default appearance and allows
# column names to be passed directly from the DataFrame.

sns.set_theme(style="whitegrid")
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

print("Revenue by region:")
print(region_revenue)
# South generated the highest total revenue at $577,070.57

#Q2: Which month generates the most revenue?

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="steelblue")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
average = monthly_revenue.mean()
percent_above = (monthly_revenue.max() - average) / average * 100

print("\nMonthly revenue:")
print(monthly_revenue)
print("Peak month:", peak_month)
print(f"Percentage above average: {percent_above:.2f}%")

# Q3: What is the distribution of order sizes?

plt.figure(figsize=(10, 6))
plt.hist(df["revenue"], bins=20, color="steelblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("\nOrder size statistics:")
print(f"Median: ${df['revenue'].median():.2f}")
print(f"Mean: ${df['revenue'].mean():.2f}")
print(f"Skewness: {df['revenue'].skew():.2f}")

# Q2: December generated the highest monthly revenue
# at $195,214.59, which was 30.30% above the monthly average.

# Q3 Finding: The distribution is right-skewed, with a mean
# of $388.70 and a median of $143.00. The median is more
# representative of a typical order because large orders
# pull the mean upward.

# Q4: Which product categories generate the most revenue?

# A horizontal bar chart makes it easy to compare revenue
# across product categories and read category names.

category_revenue = df.groupby("product_category")["revenue"].sum()
category_revenue = category_revenue.sort_values()

plt.figure(figsize=(10, 6))
plt.barh(category_revenue.index, category_revenue.values, color="seagreen")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print("\nRevenue by product category:")
print(category_revenue)

# Q6: Regional order count and average order value

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print("\nRegional summary:")
print(region_summary.round(2))

print("\nRegion with most orders:")
print(region_summary["order_count"].idxmax())

print("\nRegion with highest average order value:")
print(region_summary["average_order_value"].idxmax())

# Q6: South had the most orders at 1,465. North had the highest average order value at $423.57.

#assessment
# 1. 
# The four charts are easy to understand because they have clear titles, labeled axes, and appropriate chart types. 
# One improvement would be adding dollar amounts directly to the bars to make comparisons easier.

# 2.
# South generated $577,070.57 in revenue, which was 28.91% above the average regional revenue.
# December generated $195,214.59 in revenue, which was 30.30% above the monthly average.
# The average order value was $388.70, which was 171.82%
# higher than the median of $143.00, showing that large orders pulled the average upward.

# 3. 
# The most difficult part was deciding which chart types best represented the data and interpreting the results.
# This lab helped me understand how to turn raw sales data into useful information for business decisions.