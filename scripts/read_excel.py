import pandas as pd

# Read Excel file using row 1 as header
df = pd.read_excel(
    "data/raw/Rate Analysis Bihali Engg College.xls",
    header=1
)

# Remove completely empty rows
df.dropna(how='all', inplace=True)

# Reset index
df.reset_index(drop=True, inplace=True)

# Show first 15 rows
print("\nCLEANED DATA:\n")
print(df.head(15))

# Show column names
print("\nCOLUMN NAMES:\n")
print(df.columns)

# Save cleaned CSV
df.to_csv(
    "data/cleaned/cleaned_bihali.csv",
    index=False
)

print("\nCleaned CSV saved successfully!")