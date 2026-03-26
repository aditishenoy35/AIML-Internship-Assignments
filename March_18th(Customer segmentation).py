import numpy as np
from sklearn.cluster import KMeans

# Dataset: Income and Spending Score
X = np.array([
    [20, 30], [25, 35], [30, 40],
    [60, 70], [65, 75], [70, 80],
    [20, 80], [25, 85], [30, 90]
])

kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(X)

print("Clusters:", kmeans.labels_)