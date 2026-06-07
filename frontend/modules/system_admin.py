import streamlit as st


# =========================================================
# SYSTEM ADMIN MODULE
# =========================================================

def render_system_admin(role):

    if role != "Admin":

        st.error(
            "ACCESS DENIED"
        )

        st.stop()

    st.header(
        "Enterprise System Administration"
    )

    st.success(
        """
        Enterprise systems operational.
        """
    )

    st.info(
        f"""
        Logged in Role:
        {role}
        """
    )

    st.warning(
        """
        Administrative controls available
        only for authorized personnel.
        """
    )