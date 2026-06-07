import streamlit as st
import requests
import pandas as pd
import plotly.express as px


# =========================================================
# PROJECT EVALUATION CENTER
# =========================================================

def render_project_evaluation():

    st.header(
        "Enterprise Project Evaluation Center"
    )

    st.markdown(
        """
        Advanced enterprise intelligence engine
        for infrastructure project evaluation,
        operational risk monitoring,
        contractor assessment,
        and executive prioritization.
        """
    )

    # =====================================================
    # API
    # =====================================================

    API_URL = (
        "http://127.0.0.1:8000/project-evaluations"
    )

    response = requests.get(
        API_URL
    )

    data = response.json()

    evaluation_df = pd.DataFrame(
        data
    )

    # =====================================================
    # KPI CARDS
    # =====================================================

    total_projects = len(
        evaluation_df
    )

    average_health = round(

        evaluation_df[
            "Project Health Score"
        ].mean(),

        2
    )

    critical_projects = len(

        evaluation_df[
            evaluation_df[
                "Risk Category"
            ]
            ==
            "Critical Risk"
        ]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Evaluated Projects",
        total_projects
    )

    col2.metric(
        "Average Health Score",
        average_health
    )

    col3.metric(
        "Critical Risk Projects",
        critical_projects
    )

    st.divider()

    # =====================================================
    # PROJECT HEALTH CHART
    # =====================================================

    st.subheader(
        "Project Health Intelligence"
    )

    fig_health = px.bar(

        evaluation_df,

        x=evaluation_df.index,

        y="Project Health Score",

        color="Risk Category",

        title="Enterprise Project Health"
    )

    fig_health.update_layout(
        height=550
    )

    st.plotly_chart(
        fig_health,
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # RISK DISTRIBUTION
    # =====================================================

    st.subheader(
        "Operational Risk Distribution"
    )

    risk_counts = (

        evaluation_df[
            "Risk Category"
        ]
        .value_counts()
        .reset_index()
    )

    risk_counts.columns = [
        "Risk Category",
        "Count"
    ]

    fig_risk = px.pie(

        risk_counts,

        names="Risk Category",

        values="Count",

        title="Enterprise Risk Classification"
    )

    fig_risk.update_layout(
        height=500
    )

    st.plotly_chart(
        fig_risk,
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # EVALUATION TABLE
    # =====================================================

    st.subheader(
        "Enterprise Evaluation Table"
    )

    st.dataframe(
        evaluation_df,
        use_container_width=True,
        height=500
    )