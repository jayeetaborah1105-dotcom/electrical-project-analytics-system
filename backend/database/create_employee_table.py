import sqlite3
import bcrypt

# ---------------------------------------------------
# DATABASE CONNECTION
# ---------------------------------------------------

connection = sqlite3.connect(
    "database/project_analytics.db"
)

cursor = connection.cursor()

# ---------------------------------------------------
# CREATE EMPLOYEE TABLE
# ---------------------------------------------------

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS employees (

        employee_id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE,

        password_hash BLOB,

        full_name TEXT,

        department TEXT,

        role TEXT,

        status TEXT
    )
    """
)

# ---------------------------------------------------
# ENTERPRISE EMPLOYEE DATA
# ---------------------------------------------------

employees = [

    (
        "admin",
        bcrypt.hashpw(
            "admin123".encode(),
            bcrypt.gensalt()
        ),
        "System Administrator",
        "Administration",
        "Admin",
        "Active"
    ),

    (
        "finance",
        bcrypt.hashpw(
            "finance123".encode(),
            bcrypt.gensalt()
        ),
        "Financial Officer",
        "Finance",
        "Financial Analyst",
        "Active"
    ),

    (
        "operations",
        bcrypt.hashpw(
            "ops123".encode(),
            bcrypt.gensalt()
        ),
        "Operations Manager",
        "Operations",
        "Operations Manager",
        "Active"
    ),

    (
        "contractor",
        bcrypt.hashpw(
            "contract123".encode(),
            bcrypt.gensalt()
        ),
        "External Contractor",
        "Contractor Division",
        "Contractor",
        "Active"
    )
]

# ---------------------------------------------------
# INSERT EMPLOYEES
# ---------------------------------------------------

cursor.executemany(
    """
    INSERT OR IGNORE INTO employees (
        username,
        password_hash,
        full_name,
        department,
        role,
        status
    )

    VALUES (?, ?, ?, ?, ?, ?)
    """,
    employees
)

# ---------------------------------------------------
# SAVE DATABASE
# ---------------------------------------------------

connection.commit()

connection.close()

print(
    "Enterprise employee table created successfully."
)