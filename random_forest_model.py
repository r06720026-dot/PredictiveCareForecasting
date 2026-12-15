import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Load datasets
train = pd.read_csv("train_dataset.csv")
test = pd.read_csv("test_dataset.csv")

# Convert dates
train["Date"] = pd.to_datetime(train["Date"])
test["Date"] = pd.to_datetime(test["Date"])

# Target variable
target = "Children in HHS Care"

# Select features available from historical information
features = [
    "Year",
    "Month",
    "Day",
    "Day_of_Week",
    "Quarter",
    "Day_of_Year",
    "Lag_1",
    "Lag_7",
    "Lag_14",
    "Lag_30",
    "Rolling_Mean_7",
    "Rolling_Mean_30"
]

X_train = train[features]
y_train = train[target]

X_test = test[features]
y_test = test[target]

# Build Random Forest model
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("\nRANDOM FOREST MODEL RESULTS")

print("MAE:", mae)
print("RMSE:", rmse)
print("R2 Score:", r2)

# Save predictions
results = pd.DataFrame({
    "Date": test["Date"],
    "Actual": y_test,
    "Predicted": predictions
})

results.to_csv(
    "random_forest_predictions.csv",
    index=False
)

# Feature importance
importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFEATURE IMPORTANCE")
print(importance.to_string(index=False))

importance.to_csv(
    "random_forest_feature_importance.csv",
    index=False
)

print("\nFiles saved successfully!")