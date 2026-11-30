
import streamlit as st

from services.data_service import load_holdout_data
from services.prediction_service import get_predictions

from utils.metrics import calculate_metrics

from components.filters import render_filters
from components.predictions import render_predictions
from components.charts import render_yearly_trend


st.set_page_config(
    page_title="Housing Price Prediction",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Housing Price Prediction — Holdout Explorer")


# ============================
# Data loading
# ============================

try:
    fe_df, disp_df = load_holdout_data()

except Exception as exc:
    st.error(f"Data loading failed: {exc}")
    st.stop()


# ============================
# Filters
# ============================

year, month, region = render_filters(disp_df)


# ============================
# Prediction workflow
# ============================

if st.button("Show Predictions 🚀"):

    mask = (
        (disp_df["year"] == year) &
        (disp_df["month"] == month)
    )

    if region != "All":
        mask &= disp_df["region"] == region

    idx = disp_df.index[mask]

    if len(idx) == 0:
        st.warning("No data found for these filters.")
        st.stop()

    st.write(
        f"📅 Running predictions for **{year}-{month:02d}** "
        f"| Region: **{region}**"
    )

    try:

        # ----------------------------
        # Selected period predictions
        # ----------------------------

        selected_data = fe_df.loc[idx]

        preds, actuals = get_predictions(selected_data)

        view = disp_df.loc[
            idx,
            ["date", "region", "actual_price"]
        ].copy()

        view["prediction"] = preds

        if actuals is not None:
            if len(actuals) != len(view):
                raise ValueError(
                    "API actuals count does not match input count."
                )

            view["actual_price"] = actuals

        view = view.sort_values("date")

        metrics = calculate_metrics(
            view["actual_price"],
            view["prediction"]
        )

        render_predictions(view, metrics)

        # ----------------------------
        # Yearly trend
        # ----------------------------

        if region == "All":
            yearly_mask = disp_df["year"] == year
        else:
            yearly_mask = (
                (disp_df["year"] == year) &
                (disp_df["region"] == region)
            )

        yearly_data = disp_df.loc[yearly_mask].copy()

        yearly_idx = yearly_data.index

        yearly_preds, _ = get_predictions(
            fe_df.loc[yearly_idx]
        )

        yearly_data["prediction"] = yearly_preds

        monthly_avg = (
            yearly_data
            .groupby("month")[
                ["actual_price", "prediction"]
            ]
            .mean()
            .reset_index()
        )

        fig = render_yearly_trend(
            monthly_avg,
            year,
            region,
            month
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    except Exception as exc:
        st.error(f"Prediction workflow failed: {exc}")

else:
    st.info(
        "Choose filters and click **Show Predictions** to compute."
    )
