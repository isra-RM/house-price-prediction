import os
from pathlib import Path


# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings:

    # Model artifacts
    MODEL_PATH = Path(
        os.getenv(
            "MODEL_PATH",
            PROJECT_ROOT /"artifacts"/"models" / "xgb_best_model.pkl"
        )
    )

    # Training feature reference
    TRAIN_FEATURE_PATH = Path(
        os.getenv(
            "TRAIN_FEATURE_PATH",
            PROJECT_ROOT
            / "data"
            / "processed"
            / "feature_engineered_train.csv"
        )
    )

    # Prediction outputs
    PREDICTIONS_DIR = Path(
        os.getenv(
            "PREDICTIONS_DIR",
            PROJECT_ROOT / "data" / "predictions"
        )
    )


settings = Settings()
