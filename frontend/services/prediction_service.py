
import requests

from config import (
    PREDICTION_ENDPOINT,
    REQUEST_TIMEOUT,
)


def get_predictions(data):

    payload = data.to_dict(orient="records")

    try:
        response = requests.post(
            PREDICTION_ENDPOINT,
            json=payload,
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        result = response.json()

        predictions = result.get("predictions", [])
        actuals = result.get("actuals")

        if len(predictions) != len(payload):
            raise ValueError(
                "Prediction count does not match input count."
            )

        return predictions, actuals

    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Prediction API request failed: {exc}"
        ) from exc
