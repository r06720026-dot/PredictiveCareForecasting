import pandas as pd

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert date
df['Date'] = pd.to_datetime(df['Date'])

# Sort dates
df = df.sort_values('Date')

# Display monthly statistics
df = df.set_index('Date')

monthly_stats = df['Children in HHS Care'].resample('ME').agg(
    ['mean', 'min', 'max', 'count']
)

print("MONTHLY STATISTICS:")
print(monthly_stats)

# Display records around January to March 2025
print("\nJANUARY TO MARCH 2025 DATA:")

print(
    df.loc['2025-01-01':'2025-03-31',
           ['Children in HHS Care']]
)

# Check date gaps
date_differences = df.index.to_series().diff()

print("\nDATE GAP ANALYSIS:")
print(date_differences.value_counts().head(10))