import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def sig(z):
    return 1/(1+np.exp(-z))

def train(X, y):
    w = np.zeros(X.shape[1])
    for _ in range(5000):
        h = sig(X @ w)
        w -=  0.1 * (X.T @ (h-y)) / len(y)
    return w

iris = load_iris()
X = iris.data[:, :2]
y = (iris.target != 0).astype(int)

Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)

sc = StandardScaler()
Xtr = sc.fit_transform(Xtr)
Xte = sc.transform(Xte)

w = train(Xtr, ytr)
yp = sig(Xte @ w) > 0.5

print("Accuracy:", np.mean(yp == yte))

x1, x2 = np.meshgrid(np.arange(Xtr[:,0].min()-1, Xtr[:,0].max()+1, 0.1),
                     np.arange(Xtr[:,1].min()-1, Xtr[:,1].max()+1, 0.1))

Z = sig(np.c_[x1.ravel(), x2.ravel()] @ w) > 0.5
Z = Z.reshape(x1.shape)

plt.contourf(x1, x2, Z, alpha=0.4)
plt.scatter(Xtr[:,0], Xtr[:,1], c=ytr)
plt.xlabel("Sepal length")
plt.ylabel("Sepal width")
plt.title("Logistic Regression")
plt.savefig("plot.png")
plt.show()