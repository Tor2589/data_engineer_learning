#ML_K Means
'''
K-Means is an unsupervised machine learning algorithm used for clustering. It groups data points into k clusters based on similarity.
e.g.-> Imagine you have a basket of different fruits (apples, bananas, oranges) without labels.
You want to separate them into 3 groups based on size, color, and shape — this is clustering.

| Index | X   | Y   | What it means              |
| ----- | --- | --- | -------------------------- |
| 0     | 1   | 2   | A point at (1, 2)          |
| 1     | 1.5 | 1.8 | Close to point 0           |
| 2     | 5   | 8   | Far away, in upper right   |
| 3     | 8   | 8   | Even further right & up    |
| 4     | 1   | 0.6 | Closer to points 0, 1      |
| 5     | 9   | 11  | Very far, top-right corner |

'''

import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Sample Data
data = np.array([[1, 2], [1.5, 1.8], [5, 8],
                 [8, 8], [1, 0.6], [9, 11]])

# KMeans clustering with 2 clusters
Mykmeans = KMeans(n_clusters=2, n_init='auto')
Mykmeans.fit(data)
Centroids = Mykmeans.cluster_centers_
labels = Mykmeans.labels_

# Plotting clustered data
for i in range(len(data)):
    plt.scatter(data[i][0], data[i][1], c='blue', s=50)

# Plotting centroids
plt.scatter(Centroids[:, 0], Centroids[:, 1], marker='x', s=150, linewidths=5, color='red')
plt.title("Torpedo K-Means Clustering")
plt.grid(True)
plt.show()

#Choosing the Best k (Elbow Method)
'''
This repeats KMeans for different values of k (1 to 6).
It measures the inertia (how tight each cluster is).
Then it plots inertia vs. k to help find the "elbow" — the point after which more clusters don’t help much.
'''
inertias = []
K = range(1, len(data) + 1)  # max k = number of data points
for k in K:
    model = KMeans(n_clusters=k, n_init='auto')
    model.fit(data)
    inertias.append(model.inertia_)

plt.plot(K, inertias, 'bx-')
plt.xlabel('k')
plt.ylabel('Inertia')
plt.title('Elbow Method for Optimal k')
plt.grid(True)
plt.show()
