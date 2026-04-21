import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

# Dataset (Hours studied vs Marks)
X = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)
y = np.array([35, 40, 50, 55, 60, 65, 70, 80])

# Create and train model
model = LinearRegression()
model.fit(X, y)

# Predict values
y_pred = model.predict(X)

# Print prediction
print("Predicted Marks:", y_pred)

# Plot data points and regression line
plt.scatter(X, y)
plt.plot(X, y_pred)
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.title("Linear Regression Graph")
plt.show(block=False)
plt.pause(5)
plt.close()
