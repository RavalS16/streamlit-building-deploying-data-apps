
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Generate dataset
np.random.seed(42)

data = {
    "age_years": np.random.randint(1, 13, 1000),
    "km_driven": np.random.randint(2000, 90001, 1000),
    "engine_cc": np.random.randint(100, 351, 1000),
    "owners": np.random.randint(1, 4, 1000)
}

df = pd.DataFrame(data)

# Calculate two-wheeler price
noise = np.random.normal(0, 4000, 1000)

df["price_inr"] = (
    90000
    + 280 * df["engine_cc"]
    - 4500 * df["age_years"]
    - 0.35 * df["km_driven"]
    - 3000 * (df["owners"] - 1)
    + noise
)

# Features and target
X = df[[
    "age_years",
    "km_driven",
    "engine_cc",
    "owners"
]]

y = df["price_inr"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=8,
    random_state=42
)

model.fit(X_train, y_train)

# Model evaluation
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Model Training Completed!")
print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))

# Save model
joblib.dump(model, "two_wheeler_model.pkl")

print("Model saved successfully!")
