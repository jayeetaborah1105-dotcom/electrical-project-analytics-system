import streamlit as st


# =========================================================
# REPORTS CENTER MODULE
# =========================================================

def render_reports_center(df):

    st.header(
        "Enterprise Reports Center"
    )

    st.markdown(
        """
        Export enterprise operational intelligence,
        financial summaries, and infrastructure reports.
        """
    )

    csv = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        label="Download Enterprise Report",

        data=csv,

        file_name="enterprise_report.csv",

        mime="text/csv"
    )

    st.success(
        "Enterprise reporting systems operational."
    )