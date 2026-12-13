import pandas as pd

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

df['Date'] = pd.to_datetime(df['Date'])

# Sort dataset
df = df.sort_values('Date')

# Filter 2025 records
data_2025 = df[
    (df['Date'] >= '2025-01-01') &
    (df['Date'] <= '2025-03-31')
]

print("2025 DATA:")
print(data_2025[['Date', 'Children in HHS Care']].to_string(index=False))

print("\n2025 STATISTICS:")
print(data_2025['Children in HHS Care'].describe())

print("\nMONTHLY AVERAGES:")
print(
    data_2025.set_index('Date')['Children in HHS Care']
    .resample('ME').mean()
)