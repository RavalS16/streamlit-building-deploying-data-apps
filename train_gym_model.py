
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Generate data
np.random.seed(42)

n = 600

age = np.random.randint(18, 61, n)
visits_per_week = np.random.randint(0, 8, n)
months_active = np.random.randint(1, 37, n)

monthly_fee_inr = np.random.choice(
    [800, 1200, 1800],
    n
)

# Calculate churn probability
logit = (
    2.5
    - 0.9 * visits_per_week
    - 0.04 * months_active
)

probability = 1 / (1 + np.exp(-logit))

# Generate churned values
random_draw = np.random.random(n)

churned = (random_draw < probability).astype(int)

# Create DataFrame
df = pd.DataFrame({
    "age": age,
    "visits_per_week": visits_per_week,
    "months_active": months_active,
    "monthly_fee_inr": monthly_fee_inr,
    "churned": churned
})

# Save dataset
df.to_csv("gym_members.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print("Dataset shape:", df.shape)

# Features and target
X = df[
    [
        "age",
        "visits_per_week",
        "months_active",
        "monthly_fee_inr"
    ]
]

y = df["churned"]

# Stratified train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train Logistic Regression
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
precision = precision_score(
    y_test,
    y_pred,
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    zero_division=0
)

cm = confusion_matrix(y_test, y_pred)

print("\nModel Evaluation")
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))
print("Confusion Matrix:")
print(cm)

# Save model
joblib.dump(model, "gym_churn_model.joblib")

print("\nModel saved successfully!")
