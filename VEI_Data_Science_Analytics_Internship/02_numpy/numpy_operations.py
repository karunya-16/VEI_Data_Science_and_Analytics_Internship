"""NumPy arrays, vectorized calculations, filtering, and aggregation."""
import numpy as np

sales = np.array([
    [1200, 1500, 1700],
    [900, 1100, 1300],
    [1600, 1550, 1800],
    [1000, 1250, 1400],
], dtype=float)

print("Sales matrix:\n", sales)
print("Total sales by team:", sales.sum(axis=1))
print("Total sales by month:", sales.sum(axis=0))
print("Average sales:", sales.mean())
print("Highest sale:", sales.max())
print("Values above 1400:\n", sales[sales > 1400])
print("Monthly percentage contribution:\n", np.round(sales.sum(axis=0) / sales.sum() * 100, 2))
