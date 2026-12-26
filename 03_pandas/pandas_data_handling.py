"""Create, inspect, filter, sort, group, and export tabular data."""
import pandas as pd

data = {
    "product": ["Notebook", "Pen", "Notebook", "Pencil", "Pen", "Pencil"],
    "region": ["North", "South", "South", "North", "North", "South"],
    "units_sold": [30, 80, 25, 50, 60, 45],
    "unit_price": [50, 10, 50, 8, 10, 8],
}
df = pd.DataFrame(data)
df["revenue"] = df["units_sold"] * df["unit_price"]

print("Preview:\n", df.head())
print("\nData types:\n", df.dtypes)
print("\nSummary:\n", df.select_dtypes(include="number").describe())
print("\nRevenue by product:\n", df.groupby("product")["revenue"].sum())
print("\nNorth region:\n", df[df["region"] == "North"].sort_values("revenue", ascending=False))

df.to_csv("pandas_sales_output.csv", index=False)
print("\nSaved pandas_sales_output.csv")
