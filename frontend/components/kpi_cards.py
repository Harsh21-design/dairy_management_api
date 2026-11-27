"""
KPICards component: 4 responsive KPI cards with 40ms stagger, 600ms count-up, and real sparklines.
"""

import streamlit as st
import streamlit.components.v1 as components
from content import DISABLE_MOTION
from .formatters import format_inr
from .utils import clean_html


def _render_sparkline_bars(heights: list) -> str:
    bars = "".join(
        f'<div class="mini-bar" style="height:{h}px; --stagger-i:{idx};"></div>'
        for idx, h in enumerate(heights)
    )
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
    """Render the 4-card KPI row with 40ms stagger and 600ms count-up animation."""
    cards = [
        {
            "label": "MILK SUPPLY",
            "raw": metrics["milk_today"],
            "fmt": "liters",
            "value": f'{metrics["milk_today"]:.1f} <span class="kpi-unit">L</span>',
            "delta": _delta_pill(metrics["milk_delta_pct"], is_percent=True, invert_colors=False),
            "spark": _render_sparkline_bars(metrics["milk_spark"]),
        },
        {
            "label": "ACTIVE CUSTOMERS",
            "raw": metrics["active_customers"],
            "fmt": "int",
            "value": str(metrics["active_customers"]),
            "delta": _delta_pill(metrics["customers_delta"], is_percent=False, invert_colors=False),
            "spark": "",
        },
        {
            "label": "TOTAL REVENUE",
            "raw": metrics["revenue_today"],
            "fmt": "inr",
            "value": format_inr(metrics["revenue_today"]),
            "delta": _delta_pill(metrics["revenue_delta_pct"], is_percent=True, invert_colors=False),
            "spark": _render_sparkline_bars(metrics["revenue_spark"]),
        },
        {
            "label": "OUTSTANDING DUES",
            "raw": metrics["outstanding_dues"],
            "fmt": "inr",
            "value": format_inr(metrics["outstanding_dues"]),
            "delta": _delta_pill(metrics["dues_delta_pct"], is_percent=True, invert_colors=True),
            "spark": "",
        },
    ]

    cards_html = "".join(
        f'<article class="kpi-card stagger-item" style="--stagger-i:{idx};">'
        f'<div class="kpi-header">'
        f'<div class="kpi-title">{c["label"]}</div>'
        f'{c["delta"]}'
        f'</div>'
        f'<div class="kpi-body">'
        f'<div class="kpi-value" data-countup="{c["raw"]}" data-fmt="{c["fmt"]}">{c["value"]}</div>'
        f'{c["spark"]}'
        f'</div>'
        f'</article>'
        for idx, c in enumerate(cards)
    )

    st.markdown(
        clean_html(f'<section class="kpi-grid" aria-label="Key performance indicators">{cards_html}</section>'),
        unsafe_allow_html=True,
    )

    if not DISABLE_MOTION:
        components.html(
            """
            <script>
                (function() {
                    try {
                        var win = window.parent;
                        if (win.matchMedia && win.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
                        var els = win.document.querySelectorAll('.kpi-value[data-countup]');
                        els.forEach(function(el) {
                            var target = parseFloat(el.getAttribute('data-countup') || '0');
                            var fmt = el.getAttribute('data-fmt');
                            if (isNaN(target) || target === 0) return;
                            var duration = 600;
                            var start = null;
                            function step(ts) {
                                if (!start) start = ts;
                                var p = Math.min((ts - start) / duration, 1);
                                var eased = 1 - Math.pow(1 - p, 3);
                                var curr = target * eased;
                                if (fmt === 'liters') {
                                    el.innerHTML = curr.toFixed(1) + ' <span class="kpi-unit">L</span>';
                                } else if (fmt === 'inr') {
                                    el.textContent = '₹' + Math.round(curr).toLocaleString('en-IN');
                                } else {
                                    el.textContent = Math.round(curr).toString();
                                }
                                if (p < 1) win.requestAnimationFrame(step);
                            }
                            win.requestAnimationFrame(step);
                        });
                    } catch (e) {}
                })();
            </script>
            """,
            height=0,
            width=0,
        )
