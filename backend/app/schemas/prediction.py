
from pydantic import BaseModel


class PredictionResponse(BaseModel):
    predictions: list[float]
    actuals: list[float] | None = None


class HealthResponse(BaseModel):
    status: str
    model_path: str
    n_features_expected: int | None = None
    error: str | None = None


class LatestPredictionsResponse(BaseModel):
    file: str
    rows: int
    preview: list[dict]
