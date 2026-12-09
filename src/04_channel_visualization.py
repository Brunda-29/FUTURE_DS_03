
import pandas as pd
import matplotlib.pyplot as plt

# Load channel performance data
df = pd.read_csv("outputs/channel_performance.csv")

# Select top 10 channel groups
top_channels = df.sort_values(
    by="Conversion_Rate",
    ascending=False
).head(10)

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

plt.barh(
    top_channels["Channel_Used"],
    top_channels["Conversion_Rate"]
)

plt.title("Top 10 Marketing Channel Groups by Conversion Rate")
plt.xlabel("Conversion Rate (%)")
plt.ylabel("Channel Groups")

plt.gca().invert_yaxis()

plt.tight_layout()

# Save chart
plt.savefig("outputs/top_channel_groups.png")

plt.show()

print("Channel visualization saved successfully!")
