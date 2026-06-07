import pandas as pd
import sqlite3

# ---------------------------------------------------
# LOAD CLEANED CSV
# ---------------------------------------------------

df = pd.read_csv(
    "data/cleaned/cleaned_bihali.csv"
)

# ---------------------------------------------------
# CREATE SQLITE DATABASE
# ---------------------------------------------------

connection = sqlite3.connect(
    "database/project_analytics.db"
)

# ---------------------------------------------------
# STORE DATA INSIDE DATABASE
# ---------------------------------------------------

df.to_sql(
    "boq_items",
    connection,
    if_exists="replace",
    index=False
)

# ---------------------------------------------------
# VERIFY DATA
# ---------------------------------------------------

query = """
SELECT * FROM boq_items LIMIT 5
"""

result = pd.read_sql(
    query,
    connection
)

print("\nDATABASE PREVIEW:\n")

print(result)

# ---------------------------------------------------
# CLOSE CONNECTION
# ---------------------------------------------------

connection.close()

print("\nData successfully loaded into SQLite database!")