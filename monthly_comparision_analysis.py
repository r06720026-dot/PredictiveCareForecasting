import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Extract year and month
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

# Calculate monthly statistics
monthly = df.groupby(
    ["Year", "Month"]
)["Children in HHS Care"].agg(
    ["mean", "median", "min", "max", "count"]
).reset_index()

print("\nMONTHLY COMPARISON")
print(monthly.to_string(index=False))

# Compare monthly averages across years
comparison = monthly.pivot(
    index="Month",
    columns="Year",
    values="mean"
)

print("\nMONTH-WISE YEARLY COMPARISON")
print(comparison)

# Plot comparison
comparison.plot(
    figsize=(12, 6),
    marker="o"
)

plt.title("Monthly HHS Care Comparison: 2023–2025")
plt.xlabel("Month")
plt.ylabel("Average Children in HHS Care")
plt.xticks(range(1, 13))
plt.grid(True)
plt.legend(title="Year")
plt.tight_layout()

plt.savefig("monthly_yearly_comparison.png")
plt.show()

# Save results
monthly.to_csv(
    "monthly_comparison_results.csv",
    index=False
)

print("\nMonthly comparison completed successfully!")