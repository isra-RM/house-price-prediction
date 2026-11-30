
import streamlit as st


def render_filters(disp_df):

    years = sorted(disp_df["year"].dropna().unique())

    months = list(range(1, 13))

    regions = [
        "All",
        *sorted(disp_df["region"].dropna().unique())
    ]

    col1, col2, col3 = st.columns(3)

    with col1:
        year = st.selectbox(
            "Select Year",
            years,
            index=0
        )

    with col2:
        month = st.selectbox(
            "Select Month",
            months,
            index=0
        )

    with col3:
        region = st.selectbox(
            "Select Region",
            regions,
            index=0
        )

    return year, month, region
