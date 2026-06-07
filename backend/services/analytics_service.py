import pandas as pd

from backend.database.db_connection import (
    get_connection
)

# ---------------------------------------------------
# LOAD PROJECT DATA
# ---------------------------------------------------

def load_project_data():

    connection = get_connection()

    query = """
    SELECT * FROM boq_items
    """

    df = pd.read_sql(
        query,
        connection
    )

    connection.close()

    return df

# ---------------------------------------------------
# CLEAN DATA
# ---------------------------------------------------

def clean_project_data(df):

    # REMOVE UNNAMED COLUMNS

    df = df.loc[
        :,
        ~df.columns.str.contains("^Unnamed")
    ]

    # ---------------------------------------------------
    # NUMERIC COLUMNS
    # ---------------------------------------------------

    numeric_columns = [
        "Quantity",
        "Rate (Rs.)",
        "Amount (Rs)"
    ]

    for column in numeric_columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            ).fillna(0)

    # ---------------------------------------------------
    # TEXT COLUMNS
    # ---------------------------------------------------

    text_columns = df.select_dtypes(
        include="object"
    ).columns

    df[text_columns] = df[
        text_columns
    ].fillna("")

    return df

# ---------------------------------------------------
# EXECUTIVE KPI SUMMARY
# ---------------------------------------------------
# ---------------------------------------------------
# EXECUTIVE KPI ENGINE
# ---------------------------------------------------

def generate_kpi_summary(df):

    total_items = int(
        len(df)
    )

    total_budget = float(
        df["Amount (Rs)"].sum()
    )

    total_categories = int(
        df["DESCRIPTION"].nunique()
    )

    average_component_cost = float(
        df["Amount (Rs)"].mean()
    )

    highest_cost_item = str(
        df.groupby(
            "DESCRIPTION"
        )["Amount (Rs)"]
        .sum()
        .idxmax()
    )

    highest_cost_value = float(
        df.groupby(
            "DESCRIPTION"
        )["Amount (Rs)"]
        .sum()
        .max()
    )

    # ---------------------------------------------------
    # ENTERPRISE BUDGET LOGIC
    # ---------------------------------------------------

    enterprise_budget = 100000000

    budget_utilization = float(
        (
            total_budget /
            enterprise_budget
        ) * 100
    )

    # ---------------------------------------------------
    # RISK CLASSIFICATION
    # ---------------------------------------------------

    if budget_utilization >= 80:

        operational_risk = "High Risk"

    elif budget_utilization >= 50:

        operational_risk = "Moderate Risk"

    else:

        operational_risk = "Stable"

    # ---------------------------------------------------
    # RETURN ENTERPRISE SUMMARY
    # ---------------------------------------------------

    summary = {

        "total_items": total_items,

        "total_budget": total_budget,

        "total_categories": total_categories,

        "average_component_cost":
        average_component_cost,

        "highest_cost_item":
        highest_cost_item,

        "highest_cost_value":
        highest_cost_value,

        "budget_utilization":
        budget_utilization,

        "operational_risk":
        operational_risk
    }

    return summary
