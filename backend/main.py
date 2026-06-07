from fastapi import FastAPI

from backend.api.routes import (
    router
)

# ---------------------------------------------------
# INITIALIZE FASTAPI
# ---------------------------------------------------

app = FastAPI()

# ---------------------------------------------------
# INCLUDE API ROUTES
# ---------------------------------------------------

app.include_router(router)

# ---------------------------------------------------
# ROOT ENDPOINT
# ---------------------------------------------------

@app.get("/")

def home():

    return {
        "message":
        "Enterprise Electrical Infrastructure Intelligence API Active"
    }