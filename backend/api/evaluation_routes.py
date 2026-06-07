from fastapi import APIRouter

from backend.services.evaluation_service import (
    generate_project_evaluation
)

router = APIRouter()


# =========================================================
# PROJECT EVALUATION API
# =========================================================

@router.get("/project-evaluation")

def project_evaluation():

    df = generate_project_evaluation()

    return df.to_dict(
        orient="records"
    )