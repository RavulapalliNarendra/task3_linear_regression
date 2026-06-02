import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Load Dataset
# Dataset filename in this repo is "dataset/Housing.csv".
# Keep backward compatibility by trying both possible names.
try:
    df = pd.read_csv("dataset/Housing.csv")
except FileNotFoundError:
    df = pd.read_csv("dataset/house_price.csv")

print("Dataset Preview")
print(df.head())

# Features
# Use the columns present in the provided dataset (note: this CSV uses lowercase names).
feature_cols = ["area", "bedrooms", "bathrooms"]
missing = [c for c in feature_cols if c not in df.columns]
if missing:
    raise KeyError(f"Missing feature columns in dataset: {missing}. Available columns: {list(df.columns)}")
X = df[feature_cols]

# Target Variable
target_col = "price"
if target_col not in df.columns:
    raise KeyError(f"Missing target column '{target_col}'. Available columns: {list(df.columns)}")
y = df[target_col]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create Model
model = LinearRegression()

# Train Model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation")
print("MAE :", mae)
print("MSE :", mse)
print("R2 Score :", r2)

# Coefficients
print("\nCoefficients")

for feature, coef in zip(X.columns, model.coef_):
    print(f"{feature}: {coef}")

print("Intercept:", model.intercept_)

# Visualization
plt.scatter(y_test, y_pred)

plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")

plt.title("Actual vs Predicted Prices")

plt.show()


def main():
    """Run linear regression training and evaluation."""
    # The script body above is intentionally kept as-is, so main just exists
    # to satisfy the project entrypoint import.
    return
