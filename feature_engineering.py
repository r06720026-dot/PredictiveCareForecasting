import pandas as pd

# Step 1: Load cleaned dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Step 2: Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Step 3: Sort dates in ascending order
df = df.sort_values("Date").reset_index(drop=True)

# Step 4: Extract date features
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Day_of_Week"] = df["Date"].dt.dayofweek
df["Quarter"] = df["Date"].dt.quarter
df["Day_of_Year"] = df["Date"].dt.dayofyear

# Step 5: Create lag features
target = "Children in HHS Care"

df["Lag_1"] = df[target].shift(1)
df["Lag_7"] = df[target].shift(7)
df["Lag_14"] = df[target].shift(14)
df["Lag_30"] = df[target].shift(30)

# Step 6: Create rolling average features
df["Rolling_Mean_7"] = (
    df[target].shift(1).rolling(window=7).mean()
)

df["Rolling_Mean_30"] = (
    df[target].shift(1).rolling(window=30).mean()
)

# Step 7: Display results
print("FEATURE ENGINEERING COMPLETED!")

print("\nDataset Shape:")
print(df.shape)

print("\nNew Columns:")
print(df.columns.tolist())

print("\nFirst 10 Rows:")
print(df.head(10))

# Step 8: Save feature-engineered dataset
df.to_csv("feature_engineered_dataset.csv", index=False)

print("\nFeature-engineered dataset saved successfully!")