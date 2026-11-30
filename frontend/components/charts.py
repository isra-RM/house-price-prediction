
import plotly.express as px


def render_yearly_trend(monthly_avg, year, region, selected_month):

    fig = px.line(
        monthly_avg,
        x="month",
        y=["actual_price", "prediction"],
        markers=True,
        labels={
            "value": "Price",
            "month": "Month"
        },
        title=(
            f"Yearly Trend — {year}"
            f"{'' if region == 'All' else f' — {region}'}"
        )
    )

    fig.add_vrect(
        x0=selected_month - 0.5,
        x1=selected_month + 0.5,
        fillcolor="red",
        opacity=0.1,
        layer="below",
        line_width=0,
    )

    return fig
