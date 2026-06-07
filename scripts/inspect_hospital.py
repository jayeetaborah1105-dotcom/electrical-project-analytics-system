import pandas as pd

# Read hospital Excel file

df = pd.read_excel(
    "data/raw/Rate Analysis Super Speciality Hospital.xls",
    header=None
)

# Show first 40 rows

print(df.head(40))

# Show shape

print("\nSHAPE:")
print(df.shape)

# Save preview CSV

df.to_csv(
    "data/processed/hospital_preview.csv",
    index=False
)

print("\nPreview CSV saved!")