import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Select numerical columns
numeric_df = df.select_dtypes(include=['number'])

# Calculate correlation
correlation = numeric_df.corr()

print("CORRELATION MATRIX:")
print(correlation)

# Visualize correlation
plt.figure(figsize=(10, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Between Numerical Variables")
plt.tight_layout()

plt.savefig("correlation_heatmap.png")
plt.show()