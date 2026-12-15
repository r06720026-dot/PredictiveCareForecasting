import pandas as pd

# Load dataset
df = pd.read_csv("modeling_dataset.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Calculate date gaps
df["Gap_Days"] = df["Date"].diff().dt.days

print("\nDATE GAP DISTRIBUTION")
print(df["Gap_Days"].value_counts().sort_index())

# Count weekdays
df["Day_Name"] = df["Date"].dt.day_name()

print("\nOBSERVATIONS BY WEEKDAY")
print(df["Day_Name"].value_counts())

# Display gaps greater than one day
print("\nMISSING DATE INTERVALS")

gaps = df[df["Gap_Days"] > 1][
    ["Date", "Gap_Days"]
]

print(gaps.head(20).to_string(index=False))

# Total missing calendar dates
total_days = (
    (df["Date"].max() - df["Date"].min()).days + 1
)

print("\nTotal calendar days:", total_days)
print("Available records:", len(df))
print("Missing calendar dates:", total_days - len(df))