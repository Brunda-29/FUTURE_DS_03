import pandas as pd

# Load marketing dataset
df = pd.read_csv("data/marketing_campaign_cleaned.csv")

# Display first 5 rows
print(df.head())
# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
# Check column data types
print("\nData Types:")
print(df.dtypes)
# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Verify the conversion
print("\nUpdated Date Data Type:")
print(df["Date"].dtype)
# Descriptive statistics
print("\nDescriptive Statistics:")
print(df.describe())
# Marketing funnel totals
print("\nMarketing Funnel Totals:")

print("Total Impressions:", df["Impressions"].sum())
print("Total Clicks:", df["Clicks"].sum())
print("Total Leads:", df["Leads"].sum())
print("Total Conversions:", df["Conversions"].sum())
# Funnel conversion rates

impressions = df["Impressions"].sum()
clicks = df["Clicks"].sum()
leads = df["Leads"].sum()
conversions = df["Conversions"].sum()

print("\nFunnel Conversion Rates:")

print("Impression to Click:",
      round((clicks / impressions) * 100, 2), "%")

print("Click to Lead:",
      round((leads / clicks) * 100, 2), "%")

print("Lead to Customer:",
      round((conversions / leads) * 100, 2), "%")

print("Overall Conversion:",
      round((conversions / impressions) * 100, 2), "%")