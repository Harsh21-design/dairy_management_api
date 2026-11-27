"""
RecentActivity component: renders the last 10 milk supply entries using the shared DataTable component.
"""

import streamlit as st
from content import DASHBOARD_COPY
from .data_table import render_data_table
from .formatters import MILK_ENTRY_COLUMNS
from .utils import clean_html


def render_recent_activity(milk_entries: list, loading: bool = False) -> None:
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

    render_data_table(
        columns=MILK_ENTRY_COLUMNS,
        rows=milk_entries,
        table_id="recent_activity",
        row_key="id",
        default_sort=("created_at", "desc"),
        empty_text=DASHBOARD_COPY["recent_empty"],
        empty_hint="Go to Milk Entries in the sidebar to log your first shift delivery.",
        loading=loading,
        caption="Last 10 milk supply entries sorted by Logged At descending",
        max_rows=10,
    )

    st.markdown("</section>", unsafe_allow_html=True)
