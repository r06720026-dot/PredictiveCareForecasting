import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Extract year
df["Year"] = df["Date"].dt.year

# Calculate yearly average
yearly_data = df.groupby("Year")["Children in HHS Care"].agg(
    ["mean", "min", "max", "count"]
)

print("YEARLY HHS CARE ANALYSIS")
print(yearly_data)

# Plot yearly average
yearly_data["mean"].plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Yearly Average of Children in HHS Care")
plt.xlabel("Year")
plt.ylabel("Average Number of Children")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("yearly_hhs_trend.png")
plt.show()

print("\nYearly analysis completed!")