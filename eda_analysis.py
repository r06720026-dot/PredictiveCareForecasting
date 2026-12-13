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
import matplotlib.pyplot as plt
import pandas as pd

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Sort by date
df = df.sort_values('Date')

# Plot children in HHS care over time
plt.figure(figsize=(12, 6))

plt.plot(df['Date'], df['Children in HHS Care'])

plt.title("Children in HHS Care Over Time")
plt.xlabel("Date")
plt.ylabel("Number of Children")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("hhs_care_trend.png")
plt.show()