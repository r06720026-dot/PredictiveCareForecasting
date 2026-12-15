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
].copy()

# Sort dates
df = df.sort_values("Date")

# Extract month
df["Month"] = df["Date"].dt.month

# Select variables
columns = [
    "Children apprehended and placed in CBP custody*",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

# Calculate monthly averages
monthly = df.groupby("Month")[columns].mean()

print("\nMONTHLY MULTI-VARIABLE SUMMARY")
print(monthly.to_string())

# Create separate subplots
fig, axes = plt.subplots(
    5, 1,
    figsize=(15, 28), 
)
fig.subplots_adjust(
    hspace=1.2,
    top=0.93,
    bottom=0.05,
)

for i, column in enumerate(columns):

    axes[i].plot(
        monthly.index,
        monthly[column],
        marker="o"
    )

    axes[i].set_title(column,fontsize=10,pad=15,loc="left")
    axes[i].set_xlabel("Month")
    axes[i].set_ylabel("Average Count")
    axes[i].set_xticks(range(1, 13))
    axes[i].grid(True)

plt.suptitle(
    "Detailed Monthly Trends of HHS and CBP Variables - 2025",
    fontsize=16,
    fontweight='bold',
    y=0.99
)

plt.tight_layout()

# Save graph
plt.savefig(
    "multi_variable_detailed_2025.png",
    dpi=300
)

plt.show()

# Save monthly results
monthly.to_csv(
    "multi_variable_detailed_results.csv"
)

print("\nDetailed multi-variable analysis completed!")