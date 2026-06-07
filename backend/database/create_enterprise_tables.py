import sqlite3

# ---------------------------------------------------
# DATABASE CONNECTION
# ---------------------------------------------------

connection = sqlite3.connect(
    "database/project_analytics.db"
)

cursor = connection.cursor()

# ===================================================
# PROJECTS TABLE
# ===================================================

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS projects (

        project_id INTEGER PRIMARY KEY AUTOINCREMENT,

        project_name TEXT,

        department TEXT,

        allocated_budget REAL,

        completion_percentage REAL,

        timeline_days INTEGER,

        current_status TEXT,

        contractor_name TEXT,

        project_priority TEXT
    )
    """
)

# ===================================================
# CONTRACTORS TABLE
# ===================================================

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS contractors (

        contractor_id INTEGER PRIMARY KEY AUTOINCREMENT,

        contractor_name TEXT,

        active_projects INTEGER,

        compliance_score REAL,

        performance_score REAL,

        delay_incidents INTEGER,

        operational_status TEXT
    )
    """
)

# ===================================================
# PROJECT EVALUATIONS TABLE
# ===================================================

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS project_evaluations (

        evaluation_id INTEGER PRIMARY KEY AUTOINCREMENT,

        project_name TEXT,

        budget_score REAL,

        timeline_score REAL,

        contractor_score REAL,

        risk_score REAL,

        project_health_score REAL,

        operational_risk TEXT,

        executive_priority TEXT
    )
    """
)

# ===================================================
# PROJECT RISKS TABLE
# ===================================================

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS project_risks (

        risk_id INTEGER PRIMARY KEY AUTOINCREMENT,

        project_name TEXT,

        risk_type TEXT,

        severity TEXT,

        mitigation_status TEXT,

        detected_date TEXT
    )
    """
)

# ===================================================
# AUDIT LOG TABLE
# ===================================================

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS employee_logs (

        log_id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT,

        action_type TEXT,

        module_accessed TEXT,

        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """
)

# ===================================================
# INSERT ENTERPRISE PROJECTS
# ===================================================

projects = [

    (
        "Smart Grid Expansion",
        "Infrastructure",
        120000000,
        62,
        240,
        "Active",
        "ABC Infrastructure",
        "High"
    ),

    (
        "Hospital Electrification",
        "Healthcare Infrastructure",
        85000000,
        78,
        180,
        "Active",
        "VoltEdge Systems",
        "Medium"
    ),

    (
        "Urban Transformer Upgrade",
        "Energy Operations",
        150000000,
        41,
        320,
        "Delayed",
        "PowerGrid Solutions",
        "Critical"
    )
]

cursor.executemany(
    """
    INSERT INTO projects (

        project_name,
        department,
        allocated_budget,
        completion_percentage,
        timeline_days,
        current_status,
        contractor_name,
        project_priority

    )

    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    projects
)

# ===================================================
# INSERT CONTRACTOR DATA
# ===================================================

contractors = [

    (
        "ABC Infrastructure",
        5,
        88,
        84,
        2,
        "Stable"
    ),

    (
        "VoltEdge Systems",
        3,
        92,
        89,
        1,
        "Excellent"
    ),

    (
        "PowerGrid Solutions",
        7,
        64,
        58,
        6,
        "Under Review"
    )
]

cursor.executemany(
    """
    INSERT INTO contractors (

        contractor_name,
        active_projects,
        compliance_score,
        performance_score,
        delay_incidents,
        operational_status

    )

    VALUES (?, ?, ?, ?, ?, ?)
    """,
    contractors
)

# ===================================================
# SAVE DATABASE
# ===================================================

connection.commit()

connection.close()

print(
    "Enterprise database architecture initialized successfully."
)