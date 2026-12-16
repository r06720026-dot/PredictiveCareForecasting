import pandas as pd
import numpy as np

from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Load datasets
train = pd.read_csv("train_dataset.csv")
test = pd.read_csv("test_dataset.csv")

target = "Children in HHS Care"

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

# Build model
model = GradientBoostingRegressor(
    n_estimators=100,
    learning_rate=0.05,
    max_depth=3,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("\nGRADIENT BOOSTING RESULTS")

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
    "gradient_boosting_predictions.csv",
    index=False
)

print("\nPredictions saved successfully!")