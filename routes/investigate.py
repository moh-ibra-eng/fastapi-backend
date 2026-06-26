from fastapi import APIRouter
from schemas.investigation import InvestigationRequest
from services.investigation_service import run_investigation

router = APIRouter()

@router.post("/investigate")
def investigate(request: InvestigationRequest):

    result = run_investigation(
        request.environment
    )

    return result