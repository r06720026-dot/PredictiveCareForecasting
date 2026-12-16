import pandas as pd
import matplotlib.pyplot as plt

# Model results
data = {
    "Model": [
        "Baseline",
        "Random Forest",
        "Gradient Boosting"
    ],
    "MAE": [
        10.2681,
        64.3759,
        85.8105
    ],
    "RMSE": [
        14.0905,
        89.4098,
        108.1872
    ],
    "R2": [
        0.9935,
        0.7386,
        0.6173
    ]
}

df = pd.DataFrame(data)

print("\nMODEL PERFORMANCE COMPARISON")
print(df.to_string(index=False))

df.to_csv("model_comparison_results.csv", index=False)

# MAE comparison
plt.figure(figsize=(9, 5))
plt.bar(df["Model"], df["MAE"])
plt.title("MAE Comparison")
plt.ylabel("MAE")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("mae_comparison.png")
plt.close()

# RMSE comparison
plt.figure(figsize=(9, 5))
plt.bar(df["Model"], df["RMSE"])
plt.title("RMSE Comparison")
plt.ylabel("RMSE")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("rmse_comparison.png")
plt.close()

# R2 comparison
plt.figure(figsize=(9, 5))
plt.bar(df["Model"], df["R2"])
plt.title("R2 Score Comparison")
plt.ylabel("R2 Score")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("r2_comparison.png")
plt.close()

print("\nComparison files saved successfully!")