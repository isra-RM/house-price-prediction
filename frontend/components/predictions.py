
import streamlit as st



def render_predictions(view, metrics):

    st.subheader("Predictions vs Actuals")

    st.dataframe(
        view[
            ["date", "region", "actual_price", "prediction"]
        ].reset_index(drop=True),
        use_container_width=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "MAE",
            f"{metrics['mae']:,.0f}"
        )

    with col2:
        st.metric(
            "RMSE",
            f"{metrics['rmse']:,.0f}"
        )

    with col3:
        st.metric(
            "Avg % Error",
            f"{metrics['mape']:.2f}%"
        )
