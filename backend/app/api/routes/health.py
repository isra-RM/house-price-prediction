
from fastapi import APIRouter

from backend.app.schemas.prediction import HealthResponse
from backend.app.services.prediction_service import prediction_service


router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse
)
def health_check():

    return prediction_service.health_check()
