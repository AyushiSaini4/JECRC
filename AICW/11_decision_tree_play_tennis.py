import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree


# Play Tennis dataset
data = {
    "Outlook": [
        "Sunny",
        "Sunny",
        "Overcast",
        "Rain",
        "Rain",
        "Rain",
        "Overcast",
        "Sunny",
        "Sunny",
        "Rain",
        "Sunny",
        "Overcast",
        "Overcast",
        "Rain",
    ],
    "Temperature": [
        "Hot",
        "Hot",
        "Hot",
        "Mild",
        "Cool",
        "Cool",
        "Mild",
        "Hot",
        "Cool",
        "Mild",
        "Mild",
        "Mild",
        "Hot",
        "Mild",
    ],
    "Humidity": [
        "High",
        "High",
        "High",
        "High",
        "Normal",
        "Normal",
        "Normal",
        "High",
        "Normal",
        "Normal",
        "Normal",
        "High",
        "Normal",
        "High",
    ],
    "Wind": [
        "Weak",
        "Strong",
        "Weak",
        "Weak",
        "Weak",
        "Strong",
        "Strong",
        "Weak",
        "Weak",
        "Weak",
        "Strong",
        "Strong",
        "Weak",
        "Strong",
    ],
    "PlayTennis": [
        "No",
        "No",
        "Yes",
        "Yes",
        "Yes",
        "No",
        "Yes",
        "No",
        "Yes",
        "Yes",
        "Yes",
        "Yes",
        "Yes",
        "No",
    ],
}

df = pd.DataFrame(data)

# Convert categorical data to numbers (keep a separate encoder per column).
encoders = {}
for column in df.columns:
    encoder = LabelEncoder()
    df[column] = encoder.fit_transform(df[column])
    encoders[column] = encoder

# Features and target
X = df.drop("PlayTennis", axis=1)
y = df["PlayTennis"]

# Train decision tree
model = DecisionTreeClassifier(criterion="entropy", random_state=42)
model.fit(X, y)

# Plot the decision tree
plt.figure(figsize=(12, 8))
plot_tree(
    model,
    feature_names=X.columns,
    class_names=encoders["PlayTennis"].classes_,
    filled=True,
)
plt.title("Decision Tree Visualization")
plt.tight_layout()
plt.show(block=False)
plt.pause(5)
plt.close()

# Predict new sample
new_sample = pd.DataFrame([[2, 1, 0, 1]], columns=X.columns)  # Encoded values
prediction = model.predict(new_sample)
decoded_prediction = encoders["PlayTennis"].inverse_transform(prediction)

print("Prediction (encoded):", prediction[0])
print("Prediction (label):", decoded_prediction[0])
