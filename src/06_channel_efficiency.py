
import pandas as pd

# Load dataset
df = pd.read_csv("data/marketing_campaign_cleaned.csv")

# Group by channel group
efficiency = df.groupby("Channel_Used").agg({
    "Leads": "sum",
    "Conversions": "sum",
    "Revenue": "sum",
    "Acquisition_Cost": "sum"
})

# Calculate cost per lead
efficiency["Cost_Per_Lead"] = (
    efficiency["Acquisition_Cost"] / efficiency["Leads"]
)

# Calculate cost per conversion
efficiency["Cost_Per_Conversion"] = (
    efficiency["Acquisition_Cost"] / efficiency["Conversions"]
)

# Calculate lead-to-customer conversion rate
efficiency["Conversion_Rate"] = (
    efficiency["Conversions"] / efficiency["Leads"] * 100
)

# Calculate ROI
efficiency["ROI"] = (
    (efficiency["Revenue"] - efficiency["Acquisition_Cost"])
    / efficiency["Acquisition_Cost"] * 100
)

# Sort by ROI
efficiency = efficiency.sort_values(
    by="ROI", ascending=False
)

# Display top 10
print("Top 10 Channel Groups by ROI:")
print(efficiency.head(10).round(2).to_string())

# Save results
efficiency.to_csv("outputs/channel_efficiency.csv")

print("\nChannel efficiency analysis saved successfully!")
