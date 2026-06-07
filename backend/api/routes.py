from fastapi import APIRouter
import pandas as pd

# ===================================================
# ANALYTICS SERVICES
# ===================================================

from backend.services.analytics_service import (

    load_project_data,
    clean_project_data,
    generate_kpi_summary
)

# ===================================================
# AUTHENTICATION SERVICE
# ===================================================

from backend.services.auth_service import (
    authenticate_user
)

# ===================================================
# ENTERPRISE EVALUATION ENGINE
# ===================================================

from backend.services.evaluation_service import (
    evaluate_projects
)

# ===================================================
# DATABASE CONNECTION
# ===================================================

from backend.database.db_connection import (
    get_connection
)

# ===================================================
# INITIALIZE ROUTER
# ===================================================

router = APIRouter()

# ===================================================
# PROJECT DATA API
# ===================================================

@router.get("/projects")

def get_projects():

    df = load_project_data()

    df = clean_project_data(df)

    # ---------------------------------------------------
    # REMOVE NULL VALUES
    # ---------------------------------------------------

    df = df.replace(
        [pd.NA],
        ""
    )

    df = df.fillna("")

    # ---------------------------------------------------
    # CONVERT TO JSON RESPONSE
    # ---------------------------------------------------

    records = df.to_dict(
        orient="records"
    )

    return records

# ===================================================
# KPI SUMMARY API
# ===================================================

@router.get("/kpi-summary")

def get_kpi_summary():

    df = load_project_data()

    df = clean_project_data(df)

    summary = generate_kpi_summary(df)

    return summary

# ===================================================
# LOGIN API
# ===================================================

@router.post("/login")

def login(credentials: dict):

    username = credentials.get(
        "username"
    )

    password = credentials.get(
        "password"
    )

    result = authenticate_user(
        username,
        password
    )

    return result

# ===================================================
# ENTERPRISE PROJECT EVALUATION API
# ===================================================

@router.get("/project-evaluations")

def get_project_evaluations():

    connection = get_connection()

    # ---------------------------------------------------
    # LOAD ENTERPRISE TABLES
    # ---------------------------------------------------

    projects_df = pd.read_sql(
        "SELECT * FROM projects",
        connection
    )

    contractors_df = pd.read_sql(
        "SELECT * FROM contractors",
        connection
    )

    connection.close()

    # ---------------------------------------------------
    # RUN ENTERPRISE EVALUATION ENGINE
    # ---------------------------------------------------

    evaluations_df = evaluate_projects(
        projects_df,
        contractors_df
    )

    # ---------------------------------------------------
    # RETURN ENTERPRISE EVALUATION DATA
    # ---------------------------------------------------

    return evaluations_df.to_dict(
        orient="records"
    )