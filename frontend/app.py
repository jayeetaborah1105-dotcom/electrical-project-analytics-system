
import requests
import pandas as pd
import streamlit as st
from styles import load_css



from auth.login import login_page

from modules.executive_dashboard import (
    render_executive_dashboard
)

from modules.project_evaluation import (
    render_project_evaluation
)

from modules.financial_intelligence import (
    render_financial_intelligence
)

from modules.contractor_monitoring import (
    render_contractor_monitoring
)

from modules.reports_center import (
    render_reports_center
)

from modules.system_admin import (
    render_system_admin
)

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Enterprise Electrical Infrastructure Intelligence Platform",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()

# =========================================================
# SESSION STATE INITIALIZATION
# =========================================================

if "authenticated" not in st.session_state:

    st.session_state["authenticated"] = False

if "role" not in st.session_state:

    st.session_state["role"] = "employee"

# =========================================================
# LOGIN AUTHENTICATION
# =========================================================

if not st.session_state["authenticated"]:

    login_page()

    st.stop()

# =========================================================
# BACKEND API CONFIGURATION
# =========================================================

PROJECTS_API = (
    "http://127.0.0.1:8000/projects"
)

# =========================================================
# LOAD PROJECT DATA
# =========================================================

try:

    response = requests.get(
        PROJECTS_API
    )

    if response.status_code == 200:

        result = response.json()

        # -------------------------------------------------
        # HANDLE API RESPONSE FORMAT
        # -------------------------------------------------

        if isinstance(result, dict):

            if "data" in result:

                project_data = result["data"]

            else:

                project_data = []

        else:

            project_data = result

        df = pd.DataFrame(
            project_data
        )

    else:

        st.error(
            "Failed to load backend project data."
        )

        st.stop()

except Exception as e:

    st.error(
        f"Backend Connection Failed: {e}"
    )

    st.stop()

# =========================================================
# VALIDATE DATAFRAME
# =========================================================

if df.empty:

    st.error(
        "No enterprise infrastructure data available."
    )

    st.stop()

# =========================================================
# CLEAN DATA
# =========================================================

df = df.loc[
    :,
    ~df.columns.str.contains("^Unnamed")
]

df.fillna("", inplace=True)

filtered_df = df.copy()
# =========================================================
# NUMERIC CONVERSION
# =========================================================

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

# =========================================================
# SIDEBAR BRANDING
# =========================================================
st.sidebar.image(
    "assets/company_logo.png",
    width=140
)

st.sidebar.markdown(
    """
## PP Electricals

Enterprise Infrastructure Intelligence Platform
"""
)

st.sidebar.caption(
    "Enterprise Intelligence Suite"
)


st.sidebar.markdown("---")

st.sidebar.success(
    "🟢 Systems Operational"
)

# =========================================================
# ENTERPRISE USER PROFILE
# =========================================================

st.sidebar.divider()

st.sidebar.subheader(
    "Enterprise User Session"
)

st.sidebar.markdown(
    f"""
**Role:** {st.session_state['role']}
"""
)

st.sidebar.success(
    "Authentication Status: Active"
)

# =========================================================
# LOGOUT BUTTON
# =========================================================

if st.sidebar.button(
    "Logout"
):

    st.session_state[
        "authenticated"
    ] = False

    st.session_state[
        "role"
    ] = "employee"

    st.rerun()

# =========================================================
# ROLE-BASED ACCESS CONTROL
# =========================================================

role = st.session_state["role"]

# ---------------------------------------------------------
# ADMIN ACCESS
# ---------------------------------------------------------

if role == "Admin":

    pages = [
        "📊 Executive Dashboard",

    "🏗 Enterprise Evaluation Center",

    "📋 Project Operations",

    "💰 Financial Intelligence",

    "📦 BOQ Intelligence",

    "👷 Contractor Monitoring",

    "📄 Reports & Exports",

    "⚙ System Administration"

        
    ]

# ---------------------------------------------------------
# FINANCIAL ANALYST ACCESS
# ---------------------------------------------------------

elif role == "Financial Analyst":

    pages = [

        "📊 Executive Dashboard",

        "💰 Financial Intelligence",

        "📄 Reports & Exports"
    ]

# ---------------------------------------------------------
# OPERATIONS MANAGER ACCESS
# ---------------------------------------------------------

elif role == "Operations Manager":

    pages = [
        " 📊 Executive Dashboard",

    "🏗 Enterprise Evaluation Center",

    "📋 Project Operations",

"👷 Contractor Monitoring",

        
    ]

# ---------------------------------------------------------
# CONTRACTOR ACCESS
# ---------------------------------------------------------

elif role == "Contractor":

    pages = [

        "Project Operations"
    ]

# ---------------------------------------------------------
# DEFAULT ACCESS
# ---------------------------------------------------------

else:

    pages = [

        "Executive Dashboard"
    ]

# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

page = st.sidebar.radio(
    "Select Operational Module",
    pages
)



# =========================================================
# MAIN ENTERPRISE HEADER
# =========================================================
st.markdown(
"""
<div style="
padding:35px;
background:linear-gradient(
90deg,
#0B132B,
#1C2541,
#3A506B
);
border-radius:18px;
margin-bottom:25px;
box-shadow:0px 6px 20px rgba(0,0,0,0.2);
color:white;
">

<h1>
⚡ PP Electricals Intelligence Platform
</h1>

<p>
Executive Decision Support • Portfolio Governance • Financial Intelligence
</p>

</div>
""",
unsafe_allow_html=True
)

# =========================================================
# EXECUTIVE DASHBOARD
# =========================================================

if page == "📊 Executive Dashboard":

    render_executive_dashboard()

# =========================================================
# ENTERPRISE EVALUATION CENTER
# =========================================================

elif page == "🏗 Enterprise Evaluation Center":

    render_project_evaluation()

# =========================================================
# PROJECT OPERATIONS
# =========================================================

elif page == "Project Operations":

    st.header(
        "Project Operations Center"
    )

    st.markdown(
        """
        Enterprise operational monitoring system
        for infrastructure project execution.
        """
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=650
    )

# =========================================================
# FINANCIAL INTELLIGENCE
# =========================================================

elif page == "💰 Financial Intelligence":

    render_financial_intelligence(
        filtered_df
    )

# =========================================================
# BOQ INTELLIGENCE
# =========================================================

elif page == "📦 BOQ Intelligence":

    st.header(
        "BOQ Intelligence Center"
    )

    st.markdown(
        """
        Bill of Quantity analytics and
        infrastructure cost intelligence.
        """
    )

    boq_columns = [

        "DESCRIPTION",

        "Quantity",

        "Rate (Rs.)",

        "Amount (Rs)"
    ]

    available_columns = [

        col for col in boq_columns
        if col in filtered_df.columns
    ]

    st.dataframe(

        filtered_df[
            available_columns
        ],

        use_container_width=True,

        height=650
    )

# =========================================================
# CONTRACTOR MONITORING
# =========================================================

elif page == "👷 Contractor Monitoring":

    render_contractor_monitoring(
        filtered_df
    )

# =========================================================
# REPORTS & EXPORTS
# =========================================================

elif page == "📄 Reports & Exports":

    render_reports_center(
        filtered_df
    )

# =========================================================
# SYSTEM ADMINISTRATION
# =========================================================

elif page == "⚙ System Administration":

    render_system_admin(role)
    st.markdown("---")

st.caption(
    """
PP Electricals Enterprise Intelligence Platform

Powered by FastAPI | Streamlit | SQLite | Plotly

Confidential Internal Enterprise System
"""
)
