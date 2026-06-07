import streamlit as st
import pandas as pd
import plotly.express as px


# =========================================================
# FINANCIAL INTELLIGENCE MODULE
# =========================================================

def render_financial_intelligence(df):

    st.header(
        "Financial Intelligence Center"
    )

    st.markdown(
        """
        Enterprise financial analytics platform for
        infrastructure budgeting, expenditure analysis,
        and operational cost intelligence.
        """
    )

    # =====================================================
    # FINANCIAL SUMMARY
    # =====================================================

    total_budget = df[
        "Amount (Rs)"
    ].sum()

    average_cost = df[
        "Amount (Rs)"
    ].mean()

    highest_cost = df[
        "Amount (Rs)"
    ].max()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Budget",
        f"Rs. {total_budget:,.2f}"
    )

    col2.metric(
        "Average Cost",
        f"Rs. {average_cost:,.2f}"
    )

    col3.metric(
        "Highest Cost",
        f"Rs. {highest_cost:,.2f}"
    )

    st.divider()

    # =====================================================
    # BUDGET DISTRIBUTION
    # =====================================================

    financial_summary = (
        df.groupby(
            "DESCRIPTION"
        )["Amount (Rs)"]
        .sum()
        .reset_index()
    )

    fig_finance = px.pie(

        financial_summary,

        names="DESCRIPTION",

        values="Amount (Rs)",

        title="Enterprise Budget Allocation"
    )

    fig_finance.update_layout(
        height=650
    )

    st.plotly_chart(
        fig_finance,
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "Financial Intelligence Table"
    )

    st.dataframe(
        financial_summary,
        use_container_width=True,
        height=500
    )