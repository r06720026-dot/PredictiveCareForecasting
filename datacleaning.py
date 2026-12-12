import pandas as pd

# Load original dataset
df = pd.read_csv("DOC-20261212-WA0000.csv")

# Display original information
print("Original Dataset Shape:", df.shape)

# Remove completely empty rows
df = df.dropna(how="all")

# Remove duplicate rows
df = df.drop_duplicates()

# Remove spaces from column names
df.columns = df.columns.str.strip()

# Display missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Display dataset shape
print("\nCleaned Dataset Shape:")
print(df.shape)

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")