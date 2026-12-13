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

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# Remove commas from numerical columns
for col in df.columns:
    if df[col].dtype == 'object' and col != 'Date':
        df[col] = df[col].astype(str).str.replace(',', '', regex=False)

        # Convert to numeric wherever possible
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Check data types
print("Updated Data Types:")
print(df.dtypes)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Save converted dataset
df.to_csv("final_cleaned_dataset.csv", index=False)

print("\nData type conversion completed!")


