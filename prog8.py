import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

X = load_iris().data
k = 3

C = X[np.random.choice(len(X), k, replace=False)]

for _ in range(100):
    d = np.linalg.norm(X[:, None] - C, axis=2)
    labels = np.argmin(d, axis=1)
    C = np.array([X[labels == i].mean(axis=0) for i in range(k)])

plt.scatter(X[:,0], X[:,1], c=labels)
plt.scatter(C[:,0], C[:,1], c='black', marker='x')

plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("K-Means Clustering")
plt.show()