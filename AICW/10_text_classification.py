"""
Naive Bayes text classification example using a tiny sports/politics dataset.
"""

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB


# Sample document dataset
documents = [
    "team win the match",
    "player scored a goal",
    "government passed new law",
    "election vote results",
    "team played great game",
    "minister announced policy",
    "goal scored in match",
    "parliament election debate",
]

# Labels (sports or politics)
labels = [
    "sports",
    "sports",
    "politics",
    "politics",
    "sports",
    "politics",
    "sports",
    "politics",
]

# Convert text into numerical features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(documents)
y = labels

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Train Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, pos_label="sports", zero_division=0)
recall = recall_score(y_test, y_pred, pos_label="sports", zero_division=0)

print("Actual Labels    :", y_test)
print("Predicted Labels :", [str(label) for label in y_pred])
print("\nAccuracy  :", accuracy)
print("Precision :", precision)
print("Recall    :", recall)
