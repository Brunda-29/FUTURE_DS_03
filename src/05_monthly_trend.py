
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/marketing_campaign_cleaned.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Extract month
df["Month"] = df["Date"].dt.to_period("M")

# Calculate monthly performance
monthly_data = df.groupby("Month").agg({
    "Leads": "sum",
    "Conversions": "sum",
    "Revenue": "sum"
}).reset_index()

# Convert month to string
monthly_data["Month"] = monthly_data["Month"].astype(str)

# Plot monthly conversions
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_data["Month"],
    monthly_data["Conversions"],
    marker="o"
)

plt.title("Monthly Marketing Conversions Trend")
plt.xlabel("Month")
plt.ylabel("Total Conversions")
plt.xticks(rotation=45)

plt.tight_layout()

# Save chart
plt.savefig("outputs/monthly_conversions_trend.png")

plt.show()

# Save monthly analysis
monthly_data.to_csv(
    "outputs/monthly_performance.csv",
    index=False
)

print("Monthly trend analysis saved successfully!")
