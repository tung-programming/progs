import numpy as np
from collections import Counter
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report

iris = load_iris()
X, y = iris.data, iris.target

Xtrain, Xtest, ytrain, ytest = train_test_split(X, y, test_size=0.3, random_state=1)

yp = []

for x in Xtest:
    d = np.linalg.norm(Xtrain - x, axis=1)
    k = np.argsort(d)[:3]
    labels = ytrain[k]
    yp.append(Counter(labels).most_common(1)[0][0])

yp = np.array(yp)

print("Accuracy:", np.mean(yp == ytest))
print("Predictions:", iris.target_names[yp])
print(confusion_matrix(ytest, yp))
print(classification_report(ytest, yp))