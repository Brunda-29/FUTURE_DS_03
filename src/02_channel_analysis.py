import pandas as pd

# Load dataset
df = pd.read_csv("data/marketing_campaign_cleaned.csv")

# Display available marketing channels
print("Marketing Channels:")
print(df["Channel_Used"].value_counts())
# Group data by channel
channel_analysis = df.groupby("Channel_Used").agg({
    "Impressions": "sum",
    "Clicks": "sum",
    "Leads": "sum",
    "Conversions": "sum",
    "Revenue": "sum",
    "Acquisition_Cost": "sum"
})

# Calculate conversion rate
channel_analysis["Conversion_Rate"] = (
    channel_analysis["Conversions"] /
    channel_analysis["Leads"] * 100
)

# Sort by conversion rate
channel_analysis = channel_analysis.sort_values(
    by="Conversion_Rate", ascending=False
)

print("\nChannel Group Performance:")
print(channel_analysis.head(10).round(2))
print(channel_analysis.head(10).round(2).to_string())
print(
    channel_analysis[
        ["Leads", "Conversions", "Conversion_Rate"]
    ].head(10).round(2).to_string()
)
# Save channel analysis
channel_analysis.to_csv(
    "outputs/channel_performance.csv"
)

print("\nChannel analysis saved successfully!")