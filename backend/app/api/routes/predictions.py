
from fastapi import APIRouter, HTTPException

from backend.app.schemas.prediction import PredictionResponse
from backend.app.services.prediction_service import prediction_service


router = APIRouter()


@router.post(
    "/predict",
    response_model=PredictionResponse
)
def predict_batch(data: list[dict]):

    if not data:
        raise HTTPException(
            status_code=422,
            detail="No data provided"
        )

    try:

        return prediction_service.predict_batch(data)

    except FileNotFoundError as exc:

        raise HTTPException(
            status_code=503,
            detail=str(exc)
        )

    except ValueError as exc:

        raise HTTPException(
            status_code=422,
            detail=str(exc)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="An error occurred during prediction"
        )
