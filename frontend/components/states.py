"""
Shared UI State components: EmptyState, ErrorCard, and Skeleton.
Used consistently across every page in My Dairy App.
"""

import streamlit as st
from .utils import clean_html


def render_empty_state(icon_char: str, title: str, hint: str = "") -> None:
    """Render the shared EmptyState card."""
    hint_html = f'<div class="empty-state-hint">{hint}</div>' if hint else ""
    st.markdown(
        clean_html(f"""
        <div class="empty-state" role="status">
            <div class="empty-state-icon" aria-hidden="true">{icon_char}</div>
            <div class="empty-state-title">{title}</div>
            {hint_html}
        </div>
        """),
        unsafe_allow_html=True,
    )


def render_error_card(message: str, retry_key: str = "retry_btn") -> bool:
    """
    Render the shared ErrorCard with a Retry button.
    Returns True if the user clicked Retry.
    """
    st.markdown(
        clean_html(f'<div class="error-panel-card" role="alert">{message}</div>'),
        unsafe_allow_html=True,
    )
    return st.button("Retry", key=retry_key)


def render_skeleton(variant: str = "table", rows: int = 4) -> None:
    """
    Render the shared Skeleton loader with subtle shimmer and reserved height (CLS ≈ 0).
    variant: 'table' | 'cards'
    """
    if variant == "cards":
        items = "".join('<div class="skeleton-card"></div>' for _ in range(rows))
        st.markdown(
            clean_html(f'<div class="skeleton-grid" aria-busy="true" aria-label="Loading">{items}</div>'),
            unsafe_allow_html=True,
        )
    else:
        row_items = "".join('<div class="skeleton-row"></div>' for _ in range(rows))
        st.markdown(
            clean_html(f'<div class="skeleton-table" aria-busy="true" aria-label="Loading">{row_items}</div>'),
            unsafe_allow_html=True,
        )
