
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data" / "processed"

HOLDOUT_ENGINEERED_PATH = (
    DATA_DIR / "feature_engineered_holdout.csv"
)

HOLDOUT_META_PATH = (
    DATA_DIR / "cleaning_holdout.csv"
)

API_URL = os.getenv(
    "API_URL",
    "http://localhost:8000"
).rstrip("/")

PREDICTION_ENDPOINT = f"{API_URL}/predict"

REQUEST_TIMEOUT = 60
