# ---------------------------------------------------
# ENTERPRISE USER DATABASE
# ---------------------------------------------------

users = {

    "admin": {

        "password": "admin123",
        "role": "Admin"
    },

    "finance": {

        "password": "finance123",
        "role": "Financial Analyst"
    },

    "operations": {

        "password": "ops123",
        "role": "Operations Manager"
    },

    "contractor": {

        "password": "contract123",
        "role": "Contractor"
    }
}

# ---------------------------------------------------
# AUTHENTICATION ENGINE
# ---------------------------------------------------

def authenticate_user(
    username,
    password
):

    # ---------------------------------------------------
    # USER VALIDATION
    # ---------------------------------------------------

    if username in users:

        user = users[username]

        if password == user["password"]:

            return {

                "authenticated": True,

                "role": user["role"]
            }

    return {

        "authenticated": False
    }