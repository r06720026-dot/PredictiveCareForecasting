import pandas as pd

# Load dataset
df = pd.read_csv("modeling_dataset.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort by date
df = df.sort_values("Date").reset_index(drop=True)

# Calculate split index
split_index = int(len(df) * 0.80)

# Split dataset chronologically
train_data = df.iloc[:split_index]
test_data = df.iloc[split_index:]

# Display results
print("TRAIN-TEST SPLIT RESULTS")

print("\nTotal Records:", len(df))

print("\nTraining Records:", len(train_data))
print("Testing Records:", len(test_data))

print("\nTraining Date Range:")
print(train_data["Date"].min(), "to", train_data["Date"].max())

print("\nTesting Date Range:")
print(test_data["Date"].min(), "to", test_data["Date"].max())

# Save datasets
train_data.to_csv("train_dataset.csv", index=False)
test_data.to_csv("test_dataset.csv", index=False)

print("\nTraining and testing datasets saved successfully!")