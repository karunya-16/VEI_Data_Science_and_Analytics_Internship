"""K-Means clustering on a small illustrative customer dataset."""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

customers = pd.DataFrame({
    "annual_spend": [15, 18, 20, 22, 25, 65, 70, 72, 75, 80, 35, 40],
    "visits_per_month": [1, 2, 2, 3, 3, 8, 9, 8, 10, 9, 4, 5],
})

scaled = StandardScaler().fit_transform(customers)
model = KMeans(n_clusters=3, random_state=42, n_init=10)
customers["cluster"] = model.fit_predict(scaled)

print("Cluster assignments:\n", customers)
print("\nCluster profiles:\n", customers.groupby("cluster").mean(numeric_only=True))
