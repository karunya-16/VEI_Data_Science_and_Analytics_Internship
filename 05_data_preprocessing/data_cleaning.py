"""Demonstrate missing-value handling, duplicate removal, and encoding."""
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.DataFrame({
    "age": [22, 25, None, 28, 25, 31],
    "city": ["Chennai", "Villupuram", "Chennai", None, "Villupuram", "Salem"],
    "income": [25000, 32000, 28000, None, 32000, 41000],
})
print("Original data:\n", df)

df = df.drop_duplicates()
df["age"] = df["age"].fillna(df["age"].median())
df["city"] = df["city"].fillna(df["city"].mode()[0])
df["income"] = df["income"].fillna(df["income"].median())

scaler = MinMaxScaler()
df[["age_scaled", "income_scaled"]] = scaler.fit_transform(df[["age", "income"]])
encoded = pd.get_dummies(df, columns=["city"], dtype=int)

print("\nCleaned data:\n", df)
print("\nEncoded data:\n", encoded)
