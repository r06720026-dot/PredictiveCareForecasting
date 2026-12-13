import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert date
df['Date'] = pd.to_datetime(df['Date'])

# Set date as index
df = df.set_index('Date')

# Calculate monthly average
monthly_data = df['Children in HHS Care'].resample('ME').mean()

# Display monthly results
print("MONTHLY AVERAGE:")
print(monthly_data)

# Plot monthly trend
plt.figure(figsize=(12, 6))

plt.plot(monthly_data.index, monthly_data.values)

plt.title("Monthly Average of Children in HHS Care")
plt.xlabel("Month")
plt.ylabel("Average Number of Children")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("monthly_hhs_trend.png")
plt.show()