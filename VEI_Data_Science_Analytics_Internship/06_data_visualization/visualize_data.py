"""Create common charts and save them as image files."""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales": [120, 150, 135, 180, 210, 195],
    "profit": [25, 32, 28, 40, 48, 44],
})

plt.figure(figsize=(8, 4))
plt.plot(df["month"], df["sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_sales_line_chart.png")
plt.close()

plt.figure(figsize=(8, 4))
plt.bar(df["month"], df["profit"])
plt.title("Monthly Profit")
plt.tight_layout()
plt.savefig("monthly_profit_bar_chart.png")
plt.close()

plt.figure(figsize=(5, 4))
plt.scatter(df["sales"], df["profit"])
plt.title("Sales vs Profit")
plt.tight_layout()
plt.savefig("sales_profit_scatter_plot.png")
plt.close()

print("Saved line, bar, and scatter plot images.")
