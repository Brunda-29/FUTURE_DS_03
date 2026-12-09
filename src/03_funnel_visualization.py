
import pandas as pd
import matplotlib.pyplot as plt

# Funnel stage data
stages = [
    "Impressions to Clicks",
    "Clicks to Leads",
    "Leads to Customers"
]

conversion_rates = [8.51, 40.04, 55.02]

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(stages, conversion_rates)

plt.title("Marketing Funnel Conversion Rates")
plt.xlabel("Funnel Stages")
plt.ylabel("Conversion Rate (%)")

plt.ylim(0, 65)
plt.xticks(rotation=15)

# Display percentage values
for i, value in enumerate(conversion_rates):
    plt.text(i, value + 1, f"{value}% ", ha="center")

plt.tight_layout()

# Save chart
plt.savefig("outputs/funnel_conversion.png")

plt.show()

print("Funnel visualization saved successfully!")
