import pandas as pd

# Load cleaned dataset
df = pd.read_csv("final_cleaned_dataset.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Sort dates
df = df.sort_values("Date")

# Create complete calendar
all_dates = pd.date_range(
    start=df["Date"].min(),
    end=df["Date"].max(),
    freq="D"
)

# Find missing dates
missing_dates = all_dates.difference(df["Date"])

print("MISSING DATE INVESTIGATION")

print("\nFirst Date:", df["Date"].min())
print("Last Date:", df["Date"].max())

print("\nTotal Calendar Days:", len(all_dates))
print("Available Records:", len(df))
print("Missing Dates:", len(missing_dates))

print("\nFirst 30 Missing Dates:")

print(missing_dates[:30])

# Save missing dates
missing_df = pd.DataFrame({
    "Missing_Date": missing_dates
})

missing_df.to_csv(
    "missing_dates.csv",
    index=False
)

print("\nMissing dates saved successfully!")