
import pandas as pd

from backend.app.core.config import settings
from src.batch.run_monthly import run_monthly_predictions


class BatchService:

    def __init__(self):
        self.predictions_dir = settings.PREDICTIONS_DIR

    def run_monthly(self) -> dict:

        preds = run_monthly_predictions()

        return {
            "status": "success",
            "rows_predicted": int(len(preds)),
            "output_dir": str(self.predictions_dir)
        }

    def get_latest_predictions(
        self,
        limit: int = 5
    ) -> dict:

        self.predictions_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        files = sorted(
            self.predictions_dir.glob("preds_*.csv")
        )

        if not files:
            raise FileNotFoundError(
                "No predictions found"
            )

        latest_file = files[-1]

        df = pd.read_csv(latest_file)

        return {
            "file": latest_file.name,
            "rows": int(len(df)),
            "preview": (
                df.head(limit)
                .to_dict(orient="records")
            )
        }


batch_service = BatchService()
