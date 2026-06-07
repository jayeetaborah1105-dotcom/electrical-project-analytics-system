import streamlit as st
import requests
import pandas as pd
import plotly.express as px


def render_executive_dashboard():

    st.title("Enterprise Executive Command Center")

    st.caption(
        "Executive infrastructure intelligence platform for portfolio monitoring, risk assessment and strategic governance."
    )

    KPI_API = "http://127.0.0.1:8000/kpi-summary"
    EVALUATION_API = "http://127.0.0.1:8000/project-evaluations"

    try:

        kpi_data = requests.get(KPI_API).json()

        evaluation_data = requests.get(
            EVALUATION_API
        ).json()

        evaluation_df = pd.DataFrame(
            evaluation_data
        )

    except Exception as e:

        st.error(
            f"Failed to load enterprise intelligence data: {e}"
        )

        return

    # =====================================================
    # KPI CALCULATIONS
    # =====================================================

    total_budget = kpi_data.get(
        "total_budget",
        0
    )

    budget_utilization = kpi_data.get(
        "budget_utilization",
        0
    )

    total_projects = len(
        evaluation_df
    )

    critical_projects = len(
        evaluation_df[
            evaluation_df["risk_level"]
            ==
            "Critical Risk"
        ]
    )

    enterprise_health = round(
        evaluation_df[
            "project_health_score"
        ].mean(),
        1
    )

    average_completion = round(
        evaluation_df[
            "completion_percentage"
        ].mean(),
        1
    )

    ranking_df = evaluation_df.sort_values(
        by="project_health_score",
        ascending=False
    )

    worst_project = ranking_df.iloc[-1]

    # =====================================================
    # KPI OVERVIEW
    # =====================================================

    st.subheader(
        "Enterprise Portfolio Overview"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Projects",
        total_projects
    )

    c2.metric(
        "Portfolio Budget",
        f"₹ {total_budget:,.0f}"
    )

    c3.metric(
        "Critical Risks",
        critical_projects
    )

    c4.metric(
        "Enterprise Health",
        f"{enterprise_health}%"
    )

    st.divider()

    # =====================================================
    # EXECUTIVE ASSESSMENT
    # =====================================================

    st.subheader(
        "Strategic Executive Assessment"
    )

    st.markdown(
        f"""
### Portfolio Intelligence Summary

**Enterprise Health Score:** {enterprise_health}%

**Average Completion:** {average_completion}%

**Critical Projects:** {critical_projects}

**Primary Executive Concern:** {worst_project['project_name']}

**Recommended Action:** Immediate recovery review and executive escalation.
"""
    )

    st.divider()

    # =====================================================
    # ENTERPRISE STATUS
    # =====================================================

    st.subheader(
        "Enterprise Status"
    )

    if critical_projects > 0:

        st.error(
            f"{critical_projects} critical projects require executive attention."
        )

    if enterprise_health < 70:

        st.warning(
            "Enterprise health below target threshold."
        )

    if budget_utilization > 100:

        st.warning(
            "Budget utilization exceeds planned limits."
        )

    st.success(
        "Monitoring systems operational."
    )

    st.divider()

    # =====================================================
    # ANALYTICS
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "Project Health Ranking"
        )

        fig_health = px.bar(
            ranking_df,
            x="project_name",
            y="project_health_score",
            color="risk_level",
            text="project_health_score"
        )

        fig_health.update_layout(
            height=450,
            showlegend=False
        )

        st.plotly_chart(
            fig_health,
            use_container_width=True
        )

    with col2:

        st.subheader(
            "Budget Exposure Analysis"
        )

        fig_budget = px.bar(
            ranking_df,
            x="project_name",
            y="allocated_budget",
            color="risk_level",
            text="allocated_budget"
        )

        fig_budget.update_layout(
            height=450,
            showlegend=False
        )

        st.plotly_chart(
            fig_budget,
            use_container_width=True
        )

    st.divider()

    # =====================================================
    # PORTFOLIO REGISTER
    # =====================================================

    st.subheader(
        "Executive Portfolio Register"
    )

    portfolio_table = ranking_df[
        [
            "project_name",
            "department",
            "completion_percentage",
            "project_health_score",
            "risk_level",
            "executive_priority"
        ]
    ]

    portfolio_table.columns = [
        "Project",
        "Department",
        "Completion %",
        "Health Score",
        "Risk Level",
        "Priority"
    ]

    st.dataframe(
        portfolio_table,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================================
    # PERFORMANCE SUMMARY
    # =====================================================

    st.subheader(
        "Enterprise Performance Summary"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Completion",
        f"{average_completion}%"
    )

    c2.metric(
        "Budget Utilization",
        f"{budget_utilization:.1f}%"
    )

    c3.metric(
        "Enterprise Health",
        f"{enterprise_health}%"
    )

    st.divider()

    st.caption(
        """
Enterprise Electrical Infrastructure Intelligence Platform

Powered by FastAPI | Streamlit | SQLite | Plotly
"""
    )