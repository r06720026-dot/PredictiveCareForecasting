import pandas as pd

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values("Date")

# Select January to March 2025
data = df[
    (df["Date"] >= "2025-01-01") &
    (df["Date"] <= "2025-03-31")
].copy()

# Display daily values
print("\n2025 DAILY HHS CARE VALUES")

print(
    data[["Date", "Children in HHS Care"]]
    .to_string(index=False)
)

# Monthly statistics
data["Month"] = data["Date"].dt.month

monthly = data.groupby("Month")[
    "Children in HHS Care"
].agg(["mean", "min", "max", "count"])

print("\nMONTHLY STATISTICS")
print(monthly)

# First and last values
print("\nFIRST VALUE:")
print(data.iloc[0])

print("\nLAST VALUE:")
print(data.iloc[-1])

print("\n2025 DECLINE INVESTIGATION COMPLETED!")