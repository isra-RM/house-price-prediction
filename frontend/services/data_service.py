
import pandas as pd
import streamlit as st

from config import (
    HOLDOUT_ENGINEERED_PATH,
    HOLDOUT_META_PATH,
)


@st.cache_data
def load_holdout_data():

    fe = pd.read_csv(HOLDOUT_ENGINEERED_PATH)

    meta = pd.read_csv(
        HOLDOUT_META_PATH,
        parse_dates=["date"]
    )[["date", "city_full"]]

    if len(fe) != len(meta):
        raise ValueError(
            "Engineered and metadata holdout datasets "
            "have different lengths."
        )

    disp = pd.DataFrame(index=fe.index)

    disp["date"] = meta["date"].to_numpy()
    disp["region"] = meta["city_full"].to_numpy()

    disp["year"] = disp["date"].dt.year
    disp["month"] = disp["date"].dt.month

    disp["actual_price"] = fe["price"].to_numpy()

    return fe, disp
