import pandas as pd

# Load feature engineered dataset
df = pd.read_csv("feature_engineered_dataset.csv")

print("Original Shape:", df.shape)

# Remove rows containing missing values
df = df.dropna()

# Save prepared dataset
df.to_csv("modeling_dataset.csv", index=False)

print("\nPrepared Dataset Shape:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset preparation completed!")