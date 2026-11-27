"""
SmartInsights component: Operational alerts with severity colors and click-through navigation.
"""

import streamlit as st
from content import DASHBOARD_COPY
from .utils import clean_html


def render_smart_insights(insights: list) -> None:
    """Render Smart Insights card with clickable navigation to related pages."""
    st.markdown(
        clean_html(f"""
        <div class="saas-card" role="region" aria-label="Smart Insights">
            <div class="card-title">{DASHBOARD_COPY["insights_title"]}</div>
            <div class="card-sub">{DASHBOARD_COPY["insights_subtitle"]}</div>
        """),
        unsafe_allow_html=True,
    )

    if not insights:
        st.markdown(
            clean_html(f'<div class="insights-empty">{DASHBOARD_COPY["insights_empty"]}</div>'),
            unsafe_allow_html=True,
        )
    else:
        for idx, item in enumerate(insights):
            sev = item.get("severity", "info")
            st.markdown(
                clean_html(f"""
                <div class="insight-item insight-{sev}">
                    <span class="insight-dot insight-dot-{sev}" aria-hidden="true"></span>
                    <div class="insight-text">
                        <strong>{item["title"]}</strong><br>
                        <span>{item["detail"]}</span>
                    </div>
                </div>
                """),
                unsafe_allow_html=True,
            )
            target = item.get("target_nav")
            if target:
                if st.button(f"Open {target}", key=f"insight_nav_{idx}_{target}", use_container_width=True):
                    st.session_state["pending_nav"] = target
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
