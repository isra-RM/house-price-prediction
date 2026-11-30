
import pandas as pd

from typing import Any

from src.inference_pipeline.inference import predict
from backend.app.core.config import settings
from backend.app.api.dependencies import get_training_feature_columns


class PredictionService:

    def __init__(self):

        self.model_path = settings.MODEL_PATH

    def health_check(self) -> dict[str, Any]:

        status = {
            "model_path": str(self.model_path)
        }

        if not self.model_path.exists():

            status["status"] = "unhealthy"
            status["error"] = "Model not found"

        else:

            status["status"] = "healthy"

            feature_columns = get_training_feature_columns()

            if feature_columns is not None:
                status["n_features_expected"] = len(
                    feature_columns
                )

        return status

    def predict_batch(
        self,
        data: list[dict[str, Any]]
    ) -> dict[str, Any]:

        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Model not found at {self.model_path}"
            )

        if not data:
            raise ValueError("No data provided")

        df = pd.DataFrame(data)

        preds_df = predict(
            df,
            model_path=self.model_path
        )

        response = {
            "predictions": (
                preds_df["predicted_price"]
                .astype(float)
                .tolist()
            )
        }

        if "actual_price" in preds_df.columns:

            response["actuals"] = (
                preds_df["actual_price"]
                .astype(float)
                .tolist()
            )

        return response


prediction_service = PredictionService()
