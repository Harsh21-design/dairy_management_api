"""
Shared Tabs component with 44px touch height, 2px green underline, and smooth sliding indicator.
Ensures WCAG AA contrast in both light and dark modes on every page.
"""

import streamlit as st
from .utils import clean_html


def render_tabs(tabs: list, key_prefix: str) -> int:
    """
    Render a shared horizontal tab bar and return the active tab index (0-based).
    tabs: list of tab labels, e.g. ["All Entries", "New Entry"]
    """
    state_key = f"_active_tab_{key_prefix}"
    if state_key not in st.session_state:
        st.session_state[state_key] = 0

    # Sync from query param if clicked via accessible link/tab
    qp_val = st.query_params.get(f"tab_{key_prefix}")
    if qp_val is not None and str(qp_val).isdigit():
        idx = int(qp_val)
        if 0 <= idx < len(tabs):
            st.session_state[state_key] = idx

    active_idx = st.session_state[state_key]
    if active_idx >= len(tabs):
        active_idx = 0

    cols = st.columns([1.4 for _ in tabs] + [max(1.0, 6.0 - 1.4 * len(tabs))])
    for i, label in enumerate(tabs):
        with cols[i]:
            is_active = (i == active_idx)
            btn_type = "primary" if is_active else "secondary"
            if st.button(
                label,
                key=f"shared_tab_{key_prefix}_{i}",
                use_container_width=True,
            ):
                st.session_state[state_key] = i
                st.rerun()

    # Render the shared 2px sliding underline bar below the tab buttons
    pct_width = 100.0 / len(tabs)
    left_pct = active_idx * pct_width
    st.markdown(
        clean_html(f"""
        <div class="shared-tabs-track" role="tablist" aria-label="{key_prefix} sections">
            <div class="shared-tabs-indicator" style="width:{pct_width:.2f}%; transform:translateX({active_idx * 100}%);"></div>
        </div>
        """),
        unsafe_allow_html=True,
    )
    return active_idx
