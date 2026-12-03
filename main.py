
import pandas as pd

# Read the sales data
data = pd.read_csv("sales.csv")

# Calculate revenue for each order
data["Revenue"] = data["Quantity"] * data["Price"]

# Calculate total revenue
total_revenue = data["Revenue"].sum()

print("Total Revenue: ₹", total_revenue)

# Group sales by product
product_sales = data.groupby("Product").agg(
    Units_Sold=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
)

# Find the best-selling product
best_selling = product_sales["Units_Sold"].idxmax()

# Find the product with highest revenue
highest_revenue = product_sales["Total_Revenue"].idxmax()

print("\nProduct Sales:")
print(product_sales)

print("\nBest-Selling Product:", best_selling)
print("Highest-Revenue Product:", highest_revenue)

import matplotlib.pyplot as plt

# Create the chart
ax = product_sales["Total_Revenue"].plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Sales Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=0)

# Add revenue labels
for bar in ax.patches:
    height = bar.get_height()
    ax.annotate(
        f"₹{height:,.0f}",
        (bar.get_x() + bar.get_width() / 2, height),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

# Save the chart before displaying it
plt.savefig("revenue_chart.png", dpi=150)

print("Chart saved as revenue_chart.png")

plt.show()
