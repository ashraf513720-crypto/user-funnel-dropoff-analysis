import pandas as pd

# Load the CSV file
df = pd.read_csv("funnel_events_sample.csv")

# Define the correct funnel order
steps = [
    "visited_site",
    "signup_started",
    "details_filled",
    "email_verified",
    "purchase_completed"
]

# Count unique users at each stage
counts = (
    df.groupby("step")["user_id"]
      .nunique()
      .reindex(steps)
)

# Create a table
result = pd.DataFrame({
    "Users": counts
})

# Calculate conversion rate
result["Conversion Rate (%)"] = (
    result["Users"] /
    result["Users"].shift(1)
) * 100

# Calculate drop-off percentage
result["Drop-off (%)"] = 100 - result["Conversion Rate (%)"]

print("\nFinal Funnel Analysis")
print(result)

# Find the stage with the biggest drop-off
biggest_dropoff = result["Drop-off (%)"].idxmax()

print("\nBiggest Drop-off Stage:")
print(biggest_dropoff)

print("Drop-off Percentage:",
      round(result.loc[biggest_dropoff, "Drop-off (%)"], 2), "%")
import pandas as pd

# Load the CSV file
df = pd.read_csv("funnel_events_sample.csv")

# Funnel order
steps = [
    "visited_site",
    "signup_started",
    "details_filled",
    "email_verified",
    "purchase_completed"
]

# Count unique users
counts = (
    df.groupby("step")["user_id"]
      .nunique()
      .reindex(steps)
)

# Create results table
result = pd.DataFrame({
    "Users": counts
})

# Conversion Rate
result["Conversion Rate (%)"] = (
    result["Users"] /
    result["Users"].shift(1)
) * 100

# Drop-off
result["Drop-off (%)"] = 100 - result["Conversion Rate (%)"]

# Round values
result = result.round(2)

print("\n========== Funnel Analysis ==========\n")
print(result)

# Biggest drop-off
biggest_dropoff = result["Drop-off (%)"].idxmax()

print("\nBiggest Drop-off Stage:")
print("Details Filled → Email Verified")

print("\nDrop-off Percentage:")
print(result.loc[biggest_dropoff, "Drop-off (%)"], "%")