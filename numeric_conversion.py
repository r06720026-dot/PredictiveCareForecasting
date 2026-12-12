import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Remove commas and convert HHS Care into numbers
df["Children in HHS Care"] = (
    df["Children in HHS Care"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["Children in HHS Care"] = pd.to_numeric(
    df["Children in HHS Care"],
    errors="coerce"
)

# Check data types
print("Updated Data Types:")
print(df.dtypes)

# Display sample values
print("\nHHS Care Values:")
print(df["Children in HHS Care"].head(10))

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Save updated dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nNumeric conversion completed!")