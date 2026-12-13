import pandas as pd

# Load cleaned dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# 1. Display first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# 2. Dataset shape
print("\nDATASET SHAPE:")
print(df.shape)

# 3. Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# 4. Data types
print("\nDATA TYPES:")
print(df.dtypes)

# 5. Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# 6. Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())