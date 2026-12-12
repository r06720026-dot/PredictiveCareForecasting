import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# Display missing values
print("Missing Values in Each Column:")
print(df.isnull().sum())

# Calculate missing value percentage
print("\nMissing Value Percentage:")
print((df.isnull().sum() / len(df)) * 100)

# Count rows containing missing values
print("\nRows with Missing Values:")
print(df.isnull().any(axis=1).sum())

# Display first 15 rows containing missing values
print("\nSample Missing Value Records:")
print(df[df.isnull().any(axis=1)].head(15))

# Display data types
print("\nColumn Data Types:")
print(df.dtypes)

# Display date range
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("\nDate Range:")
print("Starting Date:", df["Date"].min())
print("Ending Date:", df["Date"].max())