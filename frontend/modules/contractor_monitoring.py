import streamlit as st
import pandas as pd
import plotly.express as px


# =========================================================
# CONTRACTOR MONITORING MODULE
# =========================================================

def render_contractor_monitoring(df):

    st.header(
        "Contractor Performance Monitoring"
    )

    contractor_df = df.copy()

    contractor_df["Performance Score"] = (
        contractor_df["Amount (Rs)"] / 100000
    )

    st.subheader(
        "Contractor Intelligence"
    )

    st.dataframe(
        contractor_df[
            [
                "DESCRIPTION",
                "Performance Score"
            ]
        ],
        use_container_width=True
    )

    st.divider()

    fig_contractor = px.bar(

        contractor_df.head(10),

        x="DESCRIPTION",

        y="Performance Score",

        title="Contractor Performance Analytics"
    )

    fig_contractor.update_layout(
        height=500
    )

    st.plotly_chart(
        fig_contractor,
        use_container_width=True
    )