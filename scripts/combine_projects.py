import pandas as pd

# Load datasets
college_df = pd.read_csv(
    "data/cleaned/cleaned_bihali.csv"
)

hospital_df = pd.read_csv(
    "data/cleaned/cleaned_hospital.csv"
)

# Add project names
college_df["Project"] = "Engineering College"

hospital_df["Project"] = "Super Speciality Hospital"

# Combine datasets
combined_df = pd.concat(
    [college_df, hospital_df],
    ignore_index=True
)

# Save combined dataset
combined_df.to_csv(
    "data/processed/all_projects.csv",
    index=False
)

print("\nCombined multi-project dataset created successfully!")