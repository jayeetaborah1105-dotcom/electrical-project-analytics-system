import pandas as pd

# Read Excel file
df = pd.read_excel(
    "data/raw/Rate Analysis Super Speciality Hospital.xls",
    header=1
)

# Remove empty rows
df.dropna(how='all', inplace=True)

# Reset index
df.reset_index(drop=True, inplace=True)

# Remove unwanted unnamed columns

df = df.loc[
    :,
    ~df.columns.str.contains("^Unnamed")
]

# Save cleaned CSV
df.to_csv(
    "data/cleaned/cleaned_hospital.csv",
    index=False
)

print("\nHospital dataset cleaned successfully!")

# Remove rows with missing descriptions

df = df.dropna(
    subset=["DESCRIPTION"]
)

# Remove repeated header rows

df = df[
    df["DESCRIPTION"] != "DESCRIPTION"
]