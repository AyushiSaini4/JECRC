import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# Load dataset
iris = load_iris()

# Use only two features for visualization
X = iris.data[:, :2]
y = iris.target

# Create Logistic Regression model
model = LogisticRegression(solver="liblinear", max_iter=300)

# Train model
model.fit(X, y)

# Predict
predictions = model.predict(X)

# Print predictions
print("Predicted Classes:")
print(predictions)

# Plot graph
plt.scatter(X[:, 0], X[:, 1], c=predictions)
plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("Logistic Regression Classification")
plt.show(block=False)
plt.pause(5)
plt.close()
