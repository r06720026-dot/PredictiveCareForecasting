import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Inspect HHS Care values
print("HHS Care Sample Values:")
print(df["Children in HHS Care"].unique()[:20])

# Check data types
print("\nData Types:")
print(df.dtypes)

# Check date conversion
print("\nDate Information:")
print(df["Date"].min())
print(df["Date"].max())

# Check numerical columns
print("\nDataset Information:")
print(df.info())