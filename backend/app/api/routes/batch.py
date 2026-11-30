
from fastapi import APIRouter, HTTPException, Query

from backend.app.schemas.batch import BatchResponse
from backend.app.schemas.prediction import LatestPredictionsResponse
from backend.app.services.batch_service import batch_service


router = APIRouter()


@router.post(
    "/run_batch",
    response_model=BatchResponse
)
def run_batch():

    try:

        return batch_service.run_monthly()

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Monthly batch execution failed"
        )


@router.get(
    "/latest_predictions",
    response_model=LatestPredictionsResponse
)
def latest_predictions(
    limit: int = Query(default=5, ge=1, le=100)
):

    try:

        return batch_service.get_latest_predictions(limit)

    except FileNotFoundError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Could not retrieve predictions"
        )
