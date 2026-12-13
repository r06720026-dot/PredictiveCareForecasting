import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Filter 2025
df = df[
    (df["Date"] >= "2025-01-01") &
    (df["Date"] <= "2025-12-31")
]

df = df.sort_values("Date")

# Select numerical variables
columns = [
    "Children apprehended and placed in CBP custody*",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

# Monthly averages
df["Month"] = df["Date"].dt.month

monthly = df.groupby("Month")[columns].mean()

print("\n2025 MONTHLY MULTI-VARIABLE ANALYSIS")
print(monthly)

# Plot trends
monthly.plot(
    figsize=(14, 7),
    marker="o"
)

plt.title("2025 Monthly Trends Across All Variables")
plt.xlabel("Month")
plt.ylabel("Average Number of Children")
plt.xticks(range(1, 13))
plt.grid(True)
plt.legend(loc="best")
plt.tight_layout()

plt.savefig("multi_variable_trend_2025.png")
plt.show()

# Save results
monthly.to_csv("multi_variable_trend_2025.csv")

print("\nMulti-variable trend analysis completed!")