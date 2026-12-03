
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# 1. LOAD SALES DATA
# =====================================

data = pd.read_csv("sales.csv")

# Calculate revenue for every order
data["Revenue"] = data["Quantity"] * data["Price"]

# =====================================
# 2. TOTAL REVENUE
# =====================================

total_revenue = data["Revenue"].sum()

print("Total Revenue: ₹", total_revenue)

# =====================================
# 3. PRODUCT-WISE SALES ANALYSIS
# =====================================

product_sales = data.groupby("Product").agg(
    Units_Sold=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
)

best_selling = product_sales["Units_Sold"].idxmax()
highest_revenue = product_sales["Total_Revenue"].idxmax()

print("\nProduct Sales:")
print(product_sales)

print("\nBest-Selling Product:", best_selling)
print("Highest-Revenue Product:", highest_revenue)

# =====================================
# 4. MONTHLY SALES ANALYSIS
# =====================================

data["Date"] = pd.to_datetime(data["Date"])

monthly_sales = data.groupby(
    data["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_sales)

print(
    "\nHighest Revenue Month:",
    monthly_sales.idxmax().strftime("%B %Y")
)

# =====================================
# 5. CATEGORY-WISE SALES ANALYSIS
# =====================================

category_sales = data.groupby("Category")["Revenue"].sum()

print("\nCategory-wise Revenue:")
print(category_sales)

print("\nHighest Revenue Category:", category_sales.idxmax())

# =====================================
# 6. PRODUCT REVENUE BAR CHART
# =====================================

plt.figure(figsize=(8, 5))

product_sales["Total_Revenue"].plot(kind="bar")

plt.title("Sales Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("revenue_chart.png", dpi=150)
plt.close()

print("\nProduct chart saved as revenue_chart.png")

# =====================================
# 7. MONTHLY REVENUE BAR CHART
# =====================================

plt.figure(figsize=(8, 5))

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("monthly_revenue_chart.png", dpi=150)
plt.close()

print("Monthly chart saved as monthly_revenue_chart.png")

# =====================================
# 8. CATEGORY REVENUE PIE CHART
# =====================================

plt.figure(figsize=(7, 7))

plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.05, 0),
    wedgeprops={"edgecolor": "white", "linewidth": 2}
)

plt.title("Revenue Distribution by Category")
plt.axis("equal")
plt.tight_layout()

plt.savefig("category_revenue_chart.png", dpi=150)
plt.close()

print("Category chart saved as category_revenue_chart.png")

# =====================================
# 9. PROJECT COMPLETED
# =====================================

print("\nSales Data Analysis Completed Successfully!")
