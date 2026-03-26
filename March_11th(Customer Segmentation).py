import numpy as np
from sklearn.cluster import KMeans

# Dataset: Annual Income (k$) and Spending Score
X = np.array([
    [15, 39],
    [16, 81],
    [17, 6],
    [18, 77],
    [19, 40],
    [20, 76],
    [60, 50],
    [62, 55],
    [65, 52],
    [70, 60]
])

# Apply K-Means
kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(X)

labels = kmeans.labels_

print("Cluster Labels:", labels)
print("Centroids:", kmeans.cluster_centers_)