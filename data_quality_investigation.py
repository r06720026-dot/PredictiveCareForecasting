import pandas as pd

# Load dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Sort dates
df = df.sort_values("Date")

# Extract year and month
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

# Monthly record counts
monthly_records = df.groupby(
    ["Year", "Month"]
).size().reset_index(name="Record_Count")

print("\nMONTHLY RECORD COUNTS")
print(monthly_records.to_string(index=False))

# Yearly summary
yearly_summary = df.groupby("Year")["Children in HHS Care"].agg(
    ["mean", "min", "max", "count"]
)

print("\nYEARLY SUMMARY")
print(yearly_summary)

# Date gaps
df["Date_Gap"] = df["Date"].diff().dt.days

print("\nDATE GAP ANALYSIS")
print(df["Date_Gap"].describe())

# Save results
monthly_records.to_csv(
    "monthly_record_counts.csv",
    index=False
)

print("\nData quality investigation completed!")