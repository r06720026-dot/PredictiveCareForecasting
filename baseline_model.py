import pandas as pd
import numpy as np

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Load datasets
train = pd.read_csv("train_dataset.csv")
test = pd.read_csv("test_dataset.csv")

# Target variable
target = "Children in HHS Care"

# Baseline prediction:
# Previous available observation's value

last_train_value = train[target].iloc[-1]

predictions = [last_train_value]

for i in range(1, len(test)):
    predictions.append(test[target].iloc[i - 1])

# Actual values
actual = test[target].values

# Evaluation
mae = mean_absolute_error(actual, predictions)

rmse = np.sqrt(mean_squared_error(actual, predictions))

r2 = r2_score(actual, predictions)

print("\nBASELINE MODEL RESULTS")

print("MAE:", mae)
print("RMSE:", rmse)
print("R2 Score:", r2)

# Save predictions
results = pd.DataFrame({
    "Actual": actual,
    "Predicted": predictions
})

results.to_csv("baseline_predictions.csv", index=False)

print("\nBaseline predictions saved successfully!")