"""
ShiftSchedule component: Daily Shift Schedule card with real styled rows.
"""

import datetime
import streamlit as st
from .utils import clean_html


def render_shift_schedule(shifts: list) -> None:
    """Render the Daily Shift Schedule panel without any raw HTML leaks."""
    month_tag = datetime.date.today().strftime("%B %Y")

    rows_html = []
    for s in shifts:
        status = s["status"]
        if status == "Active":
            pill_cls = "schedule-pill-active"
        elif status == "Done":
            pill_cls = "schedule-pill-done"
        else:
            pill_cls = "schedule-pill-pending"

        rows_html.append(
            f'<div class="schedule-item">'
            f'<div>'
            f'<div class="schedule-time">{s["time"]}</div>'
            f'<div class="schedule-label">{s["title"]}</div>'
            f'</div>'
            f'<span class="{pill_cls}">{status}</span>'
            f'</div>'
        )

    st.markdown(
        clean_html(f"""
        <section class="saas-card" aria-label="Daily Shift Schedule">
            <div class="card-header-row">
                <div class="card-title">Daily Shift Schedule</div>
                <span class="card-month-tag">{month_tag}</span>
            </div>
            <div class="card-sub">Milk collection &amp; dispatch timings</div>
            {''.join(rows_html)}
        </section>
        """),
        unsafe_allow_html=True,
    )
