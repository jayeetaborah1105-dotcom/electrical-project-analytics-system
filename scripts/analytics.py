import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "data/cleaned/cleaned_bihali.csv"
)

# Convert numeric columns
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Rate (Rs.)"] = pd.to_numeric(df["Rate (Rs.)"], errors="coerce")
df["Amount (Rs)"] = pd.to_numeric(df["Amount (Rs)"], errors="coerce")

# KPI Calculations
total_items = len(df)

total_project_cost = df["Amount (Rs)"].sum()

highest_cost_item = df.loc[
    df["Amount (Rs)"].idxmax(),
    "DESCRIPTION"
]

average_rate = df["Rate (Rs.)"].mean()

# Print analytics
print("\nPROJECT ANALYTICS\n")

print(f"Total BOQ Items: {total_items}")

print(f"Total Project Cost: Rs. {total_project_cost:,.2f}")

print(f"Highest Cost Item: {highest_cost_item}")

print(f"Average Rate: Rs. {average_rate:,.2f}")