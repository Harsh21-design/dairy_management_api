"""
KPICards component: 4 responsive KPI cards with real sparklines and proper delta color rules.
"""

import streamlit as st
from .dashboard_data import format_inr
from .utils import clean_html


def _render_sparkline_bars(heights: list) -> str:
    bars = "".join(f'<div class="mini-bar" style="height:{h}px;"></div>' for h in heights)
    return f'<div class="mini-chart-container" aria-hidden="true">{bars}</div>'


def _delta_pill(delta_val: float, is_percent: bool = True, invert_colors: bool = False) -> str:
    if delta_val > 0:
        arrow = "↑"
        sign = "+"
        is_positive_outcome = not invert_colors
    elif delta_val < 0:
        arrow = "↓"
        sign = ""
        is_positive_outcome = invert_colors
    else:
        arrow = "•"
        sign = ""
        is_positive_outcome = True

    css_cls = "kpi-trend-up" if is_positive_outcome else "kpi-trend-down"
    val_str = f"{sign}{delta_val:.0f}%" if is_percent else f"{sign}{int(delta_val)}"
    return f'<span class="{css_cls}">{arrow} {val_str}</span>'


def render_kpi_cards(metrics: dict) -> None:
    """Render the 4-card KPI row (4 cols desktop -> 2x2 tablet -> 1 col mobile)."""
    cards = [
        {
            "label": "MILK SUPPLY",
            "value": f'{metrics["milk_today"]:.1f} <span class="kpi-unit">L</span>',
            "delta": _delta_pill(metrics["milk_delta_pct"], is_percent=True, invert_colors=False),
            "spark": _render_sparkline_bars(metrics["milk_spark"]),
        },
        {
            "label": "ACTIVE CUSTOMERS",
            "value": str(metrics["active_customers"]),
            "delta": _delta_pill(metrics["customers_delta"], is_percent=False, invert_colors=False),
            "spark": "",
        },
        {
            "label": "TOTAL REVENUE",
            "value": format_inr(metrics["revenue_today"]),
            "delta": _delta_pill(metrics["revenue_delta_pct"], is_percent=True, invert_colors=False),
            "spark": _render_sparkline_bars(metrics["revenue_spark"]),
        },
        {
            "label": "OUTSTANDING DUES",
            "value": format_inr(metrics["outstanding_dues"]),
            "delta": _delta_pill(metrics["dues_delta_pct"], is_percent=True, invert_colors=True),
            "spark": "",
        },
    ]

    cards_html = "".join(
        f'<article class="kpi-card">'
        f'<div class="kpi-header">'
        f'<div class="kpi-title">{c["label"]}</div>'
        f'{c["delta"]}'
        f'</div>'
        f'<div class="kpi-body">'
        f'<div class="kpi-value">{c["value"]}</div>'
        f'{c["spark"]}'
        f'</div>'
        f'</article>'
        for c in cards
    )

    st.markdown(
        clean_html(f'<section class="kpi-grid" aria-label="Key performance indicators">{cards_html}</section>'),
        unsafe_allow_html=True,
    )
