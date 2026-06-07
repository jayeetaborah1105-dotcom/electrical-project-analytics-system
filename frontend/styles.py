import streamlit as st

def load_css():

    st.markdown("""
    <style>

    .main{
        background-color:#F8FAFC;
    }

    .block-container{
        padding-top:1rem;
        padding-left:2rem;
        padding-right:2rem;
        max-width:1600px;
    }

    h1{
        font-size:42px !important;
        font-weight:800 !important;
    }

    h2{
        font-size:30px !important;
        font-weight:700 !important;
    }

    h3{
        font-size:24px !important;
        font-weight:600 !important;
    }

    div[data-testid="stMetric"]{
        background:white;
        border-radius:15px;
        padding:15px;
        box-shadow:0 2px 12px rgba(0,0,0,0.08);
        border:1px solid #E2E8F0;
    }

    div[data-testid="stDataFrame"]{
        border-radius:15px;
        overflow:hidden;
    }

    .stAlert{
        border-radius:12px;
    }

    section[data-testid="stSidebar"]{
        background:#0F172A;
    }

    section[data-testid="stSidebar"] *{
        color:white;
    }

    </style>
    """,
    unsafe_allow_html=True)