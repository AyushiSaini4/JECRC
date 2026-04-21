import pandas as pd

# Sample data
data = {
    'Name': ['Ayushi', 'Parth', 'Muskan'],
    'Age': [19, 20, 19],
    'City': ['Jaipur', 'Udaipur', 'Kota']
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('people.csv', index=False)

print("CSV file 'people.csv' created successfully.")


























import pandas as pd

# Example: load your dataset
df = pd.read_csv("your_dataset.csv")

# Check missing values
print(df.isnull().sum())
import seaborn as sns
import matplotlib.pyplot as plt

sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Values Heatmap")
plt.show()
# Assume 'Y' is the target column
known_y_df = df[df['Y'].notnull()]
missing_y_df = df[df['Y'].isnull()]
# Mean Imputation (not ideal unless Y is independent of X)
mean_y = known_y_df['Y'].mean()
df.loc[df['Y'].isnull(), 'Y'] = mean_y
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Drop rows with missing Y
X = known_y_df.drop(columns=['Y'])
y = known_y_df['Y']

# Use a model (Linear Regression for now)
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate performance
from sklearn.metrics import mean_squared_error

y_pred = model.predict(X_val)
print("Validation RMSE:", mean_squared_error(y_val, y_pred, squared=False))
# Predict missing Y
X_missing = missing_y_df.drop(columns=['Y'])
y_missing_pred = model.predict(X_missing)

# Fill in the missing values
df.loc[df['Y'].isnull(), 'Y'] = y_missing_pred
