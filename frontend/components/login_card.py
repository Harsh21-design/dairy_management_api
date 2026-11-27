"""
LoginCard component combining BrandPanel and LoginForm inside one connected card surface.
"""

import streamlit as st
from .brand_panel import render_brand_panel
from .login_form import render_login_form


def render_login_card(api_base_url: str) -> None:
    """Render the single unified LoginCard (BrandPanel + divider + LoginForm)."""
    with st.container(border=True):
        st.markdown(render_brand_panel(), unsafe_allow_html=True)
        st.markdown('<div class="login-card-divider"></div>', unsafe_allow_html=True)
        render_login_form(api_base_url)
