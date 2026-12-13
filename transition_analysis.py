import pandas as pd

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert date
df['Date'] = pd.to_datetime(df['Date'])

# Sort dataset
df = df.sort_values('Date')

# Select December 2024 to March 2025
transition = df[
    (df['Date'] >= '2024-12-01') &
    (df['Date'] <= '2025-03-31')
].copy()

# Calculate difference between observations
transition['Previous Date'] = transition['Date'].shift(1)

transition['Gap Days'] = (
    transition['Date'] - transition['Previous Date']
).dt.days

transition['Change'] = (
    transition['Children in HHS Care'].diff()
)

# Display results
print("TRANSITION ANALYSIS:")
print(transition[
    ['Date', 'Children in HHS Care',
     'Gap Days', 'Change']
].to_string(index=False))

# Monthly summary
print("\nMONTHLY SUMMARY:")

print(
    transition.set_index('Date')['Children in HHS Care']
    .resample('ME')
    .agg(['mean', 'min', 'max', 'count'])
)

# Save results
transition.to_csv("transition_analysis_results.csv", index=False)

print("\nTransition analysis completed!")