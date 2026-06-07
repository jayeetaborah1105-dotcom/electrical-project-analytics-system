import streamlit as st
import requests

# ---------------------------------------------------
# BACKEND LOGIN API
# ---------------------------------------------------

API_URL = "http://127.0.0.1:8000/login"

# ---------------------------------------------------
# LOGIN FUNCTION
# ---------------------------------------------------
def login_page():

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.image(
            "assets/company_logo.png",
            width=220
        )

        st.markdown(
            """
 # PP Electricals Intelligence Platform

### Enterprise Access Gateway
"""
        )

        st.markdown(
            """
Secure enterprise access gateway for project monitoring,
financial intelligence, contractor analytics and executive
decision support.
"""
        )

        st.divider()

        username = st.text_input(
            "Enterprise Username"
        )

        password = st.text_input(
            "Enterprise Password",
            type="password"
        )

        login_button = st.button(
            "Authenticate Access",
            use_container_width=True
        )

        st.divider()

        st.caption(
            """
Powered by FastAPI | Streamlit | SQLite

Enterprise Intelligence Platform v1.0
"""
        )

    
    
    # ---------------------------------------------------
    # LOGIN VALIDATION
    # ---------------------------------------------------

    if login_button:

        try:

            response = requests.post(
                API_URL,
                json={
                    "username": username,
                    "password": password
                }
            )

            if response.status_code == 200:

                result = response.json()

                if result["authenticated"]:

                    st.session_state["authenticated"] = True

                    st.session_state["role"] = (
                        result["role"]
                    )

                    st.success(
                        "Authentication Successful"
                    )

                    st.rerun()

                else:

                    st.error(
                        "Invalid Enterprise Credentials"
                    )

            else:

                st.error(
                    "Authentication Server Error"
                )

        except Exception as e:

            st.error(
                f"Connection Failed: {e}"
            )