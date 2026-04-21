import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score

# -----------------------------
# 1(a) K-Means on Iris dataset
# -----------------------------
iris = load_iris()
X_iris = iris.data
y_iris = iris.target

kmeans_iris = KMeans(n_clusters=3, random_state=42, n_init=10)
kmeans_iris.fit(X_iris)
y_pred = kmeans_iris.labels_

# Cluster IDs are arbitrary. Map each cluster to its majority true class.
mapped_labels = np.zeros_like(y_pred)
for i in range(3):
    mask = y_pred == i
    if np.any(mask):
        mapped_labels[mask] = np.bincount(y_iris[mask]).argmax()

accuracy = accuracy_score(y_iris, mapped_labels)
print("Accuracy:", accuracy)

plt.figure(figsize=(7, 5))
plt.scatter(X_iris[:, 0], X_iris[:, 1], c=y_pred, cmap="viridis")
plt.scatter(
    kmeans_iris.cluster_centers_[:, 0],
    kmeans_iris.cluster_centers_[:, 1],
    s=200,
    c="red",
    marker="X",
)
plt.title("K-Means Clustering Graph (Iris)")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()

# -----------------------------------------
# 1(b) K-Means on student_data.csv (if any)
# -----------------------------------------
csv_path = Path(__file__).with_name("student_data.csv")
if csv_path.exists():
    student_data = pd.read_csv(csv_path)
else:
    # Fallback data so script still runs even if CSV is missing.
    student_data = pd.DataFrame(
        {
            "Hours_Study": [1, 2, 3, 4, 5, 6, 7, 8],
            "Sleep_Hours": [8, 7.5, 7, 6.5, 6, 5.5, 5.5, 5],
        }
    )
    print("student_data.csv not found; using sample data.")

X_student = student_data[["Hours_Study", "Sleep_Hours"]]
kmeans_student = KMeans(n_clusters=2, random_state=42, n_init=10)
student_data["Cluster"] = kmeans_student.fit_predict(X_student)

print("Clustered Data:\n")
print(student_data)

plt.figure(figsize=(7, 5))
plt.scatter(
    X_student["Hours_Study"],
    X_student["Sleep_Hours"],
    c=student_data["Cluster"],
    cmap="coolwarm",
)
centroids = kmeans_student.cluster_centers_
plt.scatter(centroids[:, 0], centroids[:, 1], marker="X", s=200, c="black")
plt.title("K-Means Clustering Graph (Student Data)")
plt.xlabel("Hours Study")
plt.ylabel("Sleep Hours")
plt.show()
