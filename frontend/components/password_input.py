"""
PasswordInput component for the Admin Login Form.
Renders a password input with inline validation message support.
"""

import streamlit as st
from .utils import clean_html


def render_password_input(
    label: str,
    placeholder: str,
    key: str = "login_password_input",
    error_text: str = "",
) -> str:
    """Render the password input field and optional inline validation message."""
    value = st.text_input(
        label,
        type="password",
        placeholder=placeholder,
        key=key,
    )
    if error_text:
        st.markdown(
            clean_html(f'<div id="password-error" class="field-error" role="alert">{error_text}</div>'),
            unsafe_allow_html=True,
        )
    return value
