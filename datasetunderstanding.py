import pandas as pd

# Load the dataset
df = pd.read_csv("DOC-20261212-WA0000.csv")

# Display first 5 rows
print(df.head())

# Display dataset information
print(df.info())

# Display number of rows and columns
print(df.shape)

# Display column names
print(df.columns)
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Check dataset size
print("\nDataset Shape:")
print(df.shape)
# DAY 2 - DATA CLEANING

# Remove completely empty rows
df = df.dropna(how='all')

# Check missing values again
print("\nMissing Values After Removing Empty Rows:")
print(df.isnull().sum())

# Check duplicate rows again
print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

# Check new dataset shape
print("\nCleaned Dataset Shape:")
print(df.shape)

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")