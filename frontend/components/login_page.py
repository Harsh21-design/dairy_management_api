"""
LoginPage component for /admin/login route.
"""

import streamlit as st
from .navbar import render_navbar
from .login_card import render_login_card


def render_login_page(current_theme: str, api_base_url: str) -> None:
    """Render the full Admin Login page with shared sticky Navbar and centered LoginCard."""
    st.markdown(render_navbar(current_theme, is_login_view=True), unsafe_allow_html=True)
    st.markdown('<main class="login-page-main">', unsafe_allow_html=True)
    render_login_card(api_base_url)
    st.markdown('</main>', unsafe_allow_html=True)
