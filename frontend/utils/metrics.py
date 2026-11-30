
import numpy as np


def calculate_metrics(y_true, y_pred):

    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)

    if len(y_true) != len(y_pred):
        raise ValueError(
            "Actual and predicted values must have equal lengths."
        )

    if len(y_true) == 0:
        raise ValueError("Cannot calculate metrics on empty data.")

    errors = y_pred - y_true

    mae = np.mean(np.abs(errors))
    rmse = np.sqrt(np.mean(errors ** 2))

    valid = y_true != 0

    mape = (
        np.mean(np.abs(errors[valid] / y_true[valid])) * 100
        if valid.any()
        else np.nan
    )

    return {
        "mae": mae,
        "rmse": rmse,
        "mape": mape,
    }
