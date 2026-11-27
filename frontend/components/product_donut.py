"""
ProductDonut component: Donut chart of supply share by product type with theme-aware center text.
"""

import plotly.graph_objects as go
import streamlit as st
from .utils import clean_html


def render_product_donut(prod_totals: dict, current_theme: str) -> None:
    """Render Product Distribution donut chart inside a styled card."""
    is_dark = (current_theme == "dark")
    center_color = "#F3F7F4" if is_dark else "#0F172A"
    sub_color = "#8A9F90" if is_dark else "#64748B"

    if prod_totals and sum(prod_totals.values()) > 0:
        labels = list(prod_totals.keys())
        values = [round(v, 1) for v in prod_totals.values()]
    else:
        labels = ["No Supply Data"]
        values = [1]

    total_liters = sum(prod_totals.values()) if prod_totals else 0.0
    summary_text = ", ".join(f"{l}: {v}L" for l, v in zip(labels, values))

    st.markdown(
        clean_html(f"""
        <div class="saas-card" role="region" aria-label="Product distribution chart: {summary_text}">
            <div class="card-title">Product Distribution</div>
            <div class="card-sub">Supply volume share by product type</div>
        """),
        unsafe_allow_html=True,
    )

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.66,
        marker=dict(colors=["#6BC42B", "#22C55E", "#38BDF8", "#EAB308", "#A855F7"]),
        textinfo="percent",
        textfont=dict(color=center_color, size=12),
        hoverinfo="label+value+percent",
        sort=False,
    )])

    fig.update_layout(
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.28,
            xanchor="center",
            x=0.5,
            font=dict(size=11, color=sub_color),
        ),
        margin=dict(t=8, b=36, l=8, r=8),
        height=230,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        annotations=[dict(
            text=f"<b>{total_liters:.1f} L</b><br><span style='font-size:11px;color:{sub_color};'>Total</span>",
            x=0.5,
            y=0.5,
            font=dict(size=18, color=center_color),
            showarrow=False,
        )],
    )

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.markdown("</div>", unsafe_allow_html=True)
