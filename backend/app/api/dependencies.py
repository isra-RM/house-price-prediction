
import pandas as pd

from backend.app.core.config import settings


def get_training_feature_columns() -> list[str] | None:

    if not settings.TRAIN_FEATURE_PATH.exists():
        return None

    train_cols = pd.read_csv(
        settings.TRAIN_FEATURE_PATH,
        nrows=1
    )

    return [
        col for col in train_cols.columns
        if col != "price"
    ]
