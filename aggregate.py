import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.month

print(df.head())

print("---Exercise 1---")

# Question: Which region brings in the most revenue?
by_region = (
    df.groupby("region")["revenue"]
      .sum()
      .reset_index()
      .sort_values("revenue", ascending=False)
)

print(by_region)

plt.bar(by_region["region"], by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

top = by_region.iloc[0]
region_avg = by_region["revenue"].mean()

print(
    "Top region:",
    top["region"],
    "$",
    round(top["revenue"], 2)
)

print(
    "Percent above region average:",
    round((top["revenue"] / region_avg - 1) * 100, 1),
    "%"
)

# Q1: The top region is South with $605,454.95 in revenue


print("---Exercise 2---")

# Question: Which month has the highest revenue?

monthly = (
    df.groupby("month")["revenue"]
      .sum()
      .reset_index()
)

plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
month_avg = monthly["revenue"].mean()

print("Peak month:", int(peak["month"]))

print(
    "Percent above monthly average:",
    round((peak["revenue"] / month_avg - 1) * 100, 1),
    "%"
)

# Q2: Revenue peaks in month 12 (December), which is 26.5% above the monthly average


print("---Exercise 3---")

# Question: Are most orders small or large?

plt.hist(df["revenue"], bins=20)

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median:", round(df["revenue"].median(), 2))
print("Mean:", round(df["revenue"].mean(), 2))

# Q3: The distribution is right-skewed. This means a few large orders
# pull the mean up, so analysts should use the median
# to describe a typical order.


print("---Exercise 4---")

# Question: Which day of the week brings in the most revenue?

df["day"] = df["order_date"].dt.day_name()

days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]

by_day = (
    df.groupby("day")["revenue"]
      .sum()
      .reindex(days)
      .reset_index()
)

plt.bar(by_day["day"], by_day["revenue"], color="seagreen")

plt.title("Revenue by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print(by_day)


print("---Exercise 5---")

# Seaborn version of Q3
# Question: Are most orders small or large? (Seaborn version)

sns.histplot(df["revenue"], bins=20)

plt.title("Order Size Distribution (Seaborn)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.savefig("charts/q5_seaborn.png")
plt.show()

# Q5: Seaborn looks cleaner and needed fewer lines of code than matplotlib.


print("---Exercise 6---")

# Q6: Revenue and order count per region

by_region_agg = (
    df.groupby("region")
      .agg({"revenue": "sum", "order_id": "count"})
      .reset_index()
)

by_region_agg["aov"] = (
    by_region_agg["revenue"] / by_region_agg["order_id"]
)

print(by_region_agg)

print(
    "Most orders:",
    by_region_agg.loc[
        by_region_agg["order_id"].idxmax(),
        "region"
    ]
)

print(
    "Highest AOV:",
    by_region_agg.loc[
        by_region_agg["aov"].idxmax(),
        "region"
    ]
)

# Most orders: South
# Highest average order value: North


# Self-Assessment

# 1. Yes, I think so. Every chart has a title and labels, so you can tell
#    what it's showing. The bar chart shows that South is the highest, and the
#    line chart shows that December is the peak month.

# 2. Q1: South made $605,454.95 in revenue, which is 18.6% above the average region.
#    Q2: December was the best month, 26.5% above the average month.
#    Q3: The median order is $144.90, but the mean is $409.32, so some big
#    orders are making the average higher.

# 3. The dates were confusing because I didn't know I had to convert order_date
#    before using .dt. Also, plt.show() made it look like my code froze until I
#    closed the chart window.