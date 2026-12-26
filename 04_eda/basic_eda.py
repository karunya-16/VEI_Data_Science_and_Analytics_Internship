"""Basic exploratory data analysis using a reproducible sample dataset."""
import pandas as pd

df = pd.DataFrame({
    "age": [21, 24, 22, 29, 31, 26, 24, 28, 23, 30],
    "study_hours": [2, 4, 3, 6, 7, 5, 4, 6, 3, 7],
    "attendance": [75, 82, 80, 91, 95, 88, 84, 90, 78, 94],
    "result": [55, 65, 61, 78, 85, 74, 68, 80, 60, 86],
})

print("Shape:", df.shape)
print("\nFirst rows:\n", df.head())
print("\nColumn information:")
df.info()
print("\nMissing values:\n", df.isnull().sum())
print("\nDescriptive statistics:\n", df.describe())
print("\nCorrelation matrix:\n", df.corr(numeric_only=True))
print("\nAverage result by attendance band:")
df["attendance_band"] = pd.cut(df["attendance"], bins=[0, 80, 90, 100],
                               labels=["Below 80", "80-90", "Above 90"])
print(df.groupby("attendance_band", observed=False)["result"].mean())
