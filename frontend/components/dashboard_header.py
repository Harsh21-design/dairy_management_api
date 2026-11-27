"""
DashboardHeader component: greeting, date, active shift pill, theme toggle, Refresh, Last updated, Logout.
"""

import datetime
import streamlit as st
from content import SHIFT_CUTOFF_HOUR, DASHBOARD_COPY
from .theme_toggle import render_theme_toggle
from .utils import clean_html


def render_dashboard_header(current_theme: str, user_info: dict, last_updated_str: str) -> None:
    """Render the top executive header bar on the Admin Dashboard."""
    now = datetime.datetime.now()
    hour = now.hour
    if 5 <= hour < 12:
        greeting = "Good morning"
    elif 12 <= hour < 17:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"

    admin_name = (user_info or {}).get("full_name") or DASHBOARD_COPY["default_admin_name"]
    if admin_name.lower() == "admin":
        admin_name = DASHBOARD_COPY["default_admin_name"]

    date_str = now.strftime("%A, %d %B %Y")
    shift_label = "Morning Shift Active" if hour < SHIFT_CUTOFF_HOUR else "Evening Shift Active"

    col_left, col_mid, col_right = st.columns([4.8, 2.2, 3.0])

    with col_left:
        st.markdown(
            clean_html(f"""
            <header class="dash-top-header">
                <div class="dash-greeting-text">{greeting}, {admin_name}</div>
                <div class="dash-date-text">{date_str}</div>
            </header>
            """),
            unsafe_allow_html=True,
        )

    with col_mid:
        st.markdown(
            clean_html(f"""
            <div class="shift-pill-wrap">
                <span class="shift-badge-active">
                    <span class="shift-dot" aria-hidden="true"></span>
                    <span>{shift_label}</span>
                </span>
            </div>
            """),
            unsafe_allow_html=True,
        )

    with col_right:
        b1, b2, b3 = st.columns([1.0, 1.1, 1.0])
        with b1:
            st.markdown(
                clean_html(f'<div class="dash-toggle-wrap">{render_theme_toggle(current_theme)}</div>'),
                unsafe_allow_html=True,
            )
        with b2:
            if st.button("Refresh", key="dash_refresh_btn", use_container_width=True):
                st.cache_data.clear()
                st.session_state["_last_updated"] = datetime.datetime.now().strftime("%H:%M")
                st.rerun()
        with b3:
            if st.button("Logout", key="dash_logout_btn", use_container_width=True):
                for k in ["authenticated", "username", "access_token", "user_info"]:
                    st.session_state[k] = False if k == "authenticated" else ({} if k == "user_info" else "")
                st.session_state["landing_view"] = "home"
                st.query_params.clear()
                st.rerun()

        st.markdown(
            clean_html(f'<div class="last-updated-text">Last updated: {last_updated_str}</div>'),
            unsafe_allow_html=True,
        )
