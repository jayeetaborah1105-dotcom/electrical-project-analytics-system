import pandas as pd

# ---------------------------------------------------
# LOAD RAW EXCEL FILE
# ---------------------------------------------------

df = pd.read_excel(
    "data/raw/Rate Analysis Bihali Engg College.xls",
    header=1
)

print("\nRaw dataset loaded successfully!")

# ---------------------------------------------------
# REMOVE EMPTY ROWS
# ---------------------------------------------------

df.dropna(
    how="all",
    inplace=True
)

# ---------------------------------------------------
# REMOVE UNWANTED COLUMNS
# ---------------------------------------------------

df = df.loc[
    :,
    ~df.columns.str.contains("^Unnamed")
]

# ---------------------------------------------------
# REMOVE INVALID HEADER ROWS
# ---------------------------------------------------

df = df[
    df["DESCRIPTION"] != "DESCRIPTION"
]

# ---------------------------------------------------
# REMOVE ROWS WITH EMPTY DESCRIPTIONS
# ---------------------------------------------------

df = df.dropna(
    subset=["DESCRIPTION"]
)

# ---------------------------------------------------
# RESET INDEX
# ---------------------------------------------------

df.reset_index(
    drop=True,
    inplace=True
)

# ---------------------------------------------------
# CONVERT NUMERIC COLUMNS
# ---------------------------------------------------

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["Rate (Rs.)"] = pd.to_numeric(
    df["Rate (Rs.)"],
    errors="coerce"
)

df["Amount (Rs)"] = pd.to_numeric(
    df["Amount (Rs)"],
    errors="coerce"
)

# ---------------------------------------------------
# SAVE CLEANED DATASET
# ---------------------------------------------------

df.to_csv(
    "data/cleaned/cleaned_bihali.csv",
    index=False
)

# ---------------------------------------------------
# SUCCESS MESSAGE
# ---------------------------------------------------

print("\nDataset cleaned successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nPreview:")
print(df.head())