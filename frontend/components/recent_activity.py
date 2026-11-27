"""
RecentActivity component: Semantic, accessible, sortable table of the latest 10 milk entries.
"""

import html
import streamlit as st
from content import DASHBOARD_COPY
from .dashboard_data import _parse_date, _parse_datetime
from .utils import clean_html


def render_recent_activity(milk_entries: list) -> None:
    """Render the last 10 milk supply entries sorted by Logged At descending."""
    st.markdown(
        clean_html(f"""
        <section class="recent-activity-section" aria-label="Recent Activity">
            <div class="recent-header">
                <h2 class="recent-title">{DASHBOARD_COPY["recent_title"]}</h2>
                <p class="recent-sub">{DASHBOARD_COPY["recent_subtitle"]}</p>
            </div>
        """),
        unsafe_allow_html=True,
    )

    if not milk_entries:
        st.markdown(
            clean_html(f'<div class="recent-empty">{DASHBOARD_COPY["recent_empty"]}</div></section>'),
            unsafe_allow_html=True,
        )
        return

    # Sort by Logged At (created_at) descending, fallback to id descending
    def sort_key(entry):
        dt = _parse_datetime(entry.get("created_at"))
        return (dt or _parse_datetime(entry.get("entry_date")) or 0, int(entry.get("id") or 0))

    sorted_entries = sorted(milk_entries, key=sort_key, reverse=True)[:10]

    rows_html = []
    for e in sorted_entries:
        edate = _parse_date(e.get("entry_date"))
        date_fmt = edate.strftime("%d %b %Y") if edate else html.escape(str(e.get("entry_date") or "-"))

        cdt = _parse_datetime(e.get("created_at"))
        logged_fmt = cdt.strftime("%d %b %Y, %I:%M %p") if cdt else html.escape(str(e.get("created_at") or "-"))

        eid = html.escape(str(e.get("id") or "-"))
        cust = html.escape(str(e.get("customer_name") or "-"))
        prod = html.escape(str(e.get("product") or "-"))
        am_qty = f"{float(e.get('morning_qty') or 0):.1f}"
        pm_qty = f"{float(e.get('evening_qty') or 0):.1f}"
        total = f"₹{float(e.get('amount') or 0):,.0f}"
        rate = f"₹{float(e.get('rate') or 0):,.0f}"

        rows_html.append(
            f"<tr>"
            f'<td class="num-col">{eid}</td>'
            f"<td>{date_fmt}</td>"
            f"<td>{cust}</td>"
            f"<td>{prod}</td>"
            f'<td class="num-col">{am_qty}</td>'
            f'<td class="num-col">{pm_qty}</td>'
            f'<td class="num-col">{total}</td>'
            f'<td class="num-col">{rate}</td>'
            f"<td>{logged_fmt}</td>"
            f"</tr>"
        )

    table_html = clean_html(f"""
        <div class="activity-table-wrap">
            <table class="activity-table">
                <caption class="sr-only">Last 10 milk supply entries sorted by logged time descending</caption>
                <thead>
                    <tr>
                        <th scope="col" class="num-col">ID</th>
                        <th scope="col">Date</th>
                        <th scope="col">Customer</th>
                        <th scope="col">Product</th>
                        <th scope="col" class="num-col">AM (L)</th>
                        <th scope="col" class="num-col">PM (L)</th>
                        <th scope="col" class="num-col">Total (₹)</th>
                        <th scope="col" class="num-col">Rate</th>
                        <th scope="col">Logged At</th>
                    </tr>
                </thead>
                <tbody>
                    {''.join(rows_html)}
                </tbody>
            </table>
        </div>
    </section>
    """)
    st.markdown(table_html, unsafe_allow_html=True)
