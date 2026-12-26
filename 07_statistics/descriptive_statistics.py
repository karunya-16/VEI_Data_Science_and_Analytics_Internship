"""Calculate descriptive statistics and correlation."""
import pandas as pd

df = pd.DataFrame({
    "delivery_days": [2, 3, 4, 2, 5, 3, 4, 2, 6, 3],
    "customer_rating": [4.5, 4.2, 3.9, 4.7, 3.5, 4.1, 3.8, 4.8, 3.2, 4.3],
})

for column in df.columns:
    print(f"\n{column}")
    print("Mean:", round(df[column].mean(), 2))
    print("Median:", round(df[column].median(), 2))
    print("Mode:", df[column].mode().tolist())
    print("Standard deviation:", round(df[column].std(), 2))
    print("Minimum / Maximum:", df[column].min(), "/", df[column].max())

print("\nCorrelation:\n", df.corr())
