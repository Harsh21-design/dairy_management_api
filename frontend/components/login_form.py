"""
LoginForm component for the Admin Login Card.
Handles form rendering, validation, API submission to POST /auth/login, and accessibility enhancements.
"""

import requests
import streamlit as st
import streamlit.components.v1 as components
from content import LOGIN_COPY
from .password_input import render_password_input
from .utils import clean_html


def _inject_form_a11y(focus_password: bool = False, has_username_err: bool = False, has_password_err: bool = False) -> None:
    """
    Enhance rendered Streamlit form inputs with autocomplete, autofocus,
    eye-toggle aria-labels, and aria-describedby error links.
    """
    focus_target = "password" if focus_password else "username"
    u_err = "true" if has_username_err else "false"
    p_err = "true" if has_password_err else "false"

    components.html(
        f"""
        <script>
            (function() {{
                try {{
                    var doc = window.parent.document;
                    var uInput = doc.querySelector('input[placeholder="{LOGIN_COPY["username_placeholder"]}"]');
                    var pInput = doc.querySelector('input[placeholder="{LOGIN_COPY["password_placeholder"]}"]');

                    if (uInput) {{
                        uInput.setAttribute('autocomplete', 'username');
                        uInput.setAttribute('aria-required', 'true');
                        if ({u_err}) {{
                            uInput.setAttribute('aria-invalid', 'true');
                            uInput.setAttribute('aria-describedby', 'username-error');
                        }} else {{
                            uInput.removeAttribute('aria-invalid');
                        }}
                    }}

                    if (pInput) {{
                        pInput.setAttribute('autocomplete', 'current-password');
                        pInput.setAttribute('aria-required', 'true');
                        if ({p_err}) {{
                            pInput.setAttribute('aria-invalid', 'true');
                            pInput.setAttribute('aria-describedby', 'password-error');
                        }} else {{
                            pInput.removeAttribute('aria-invalid');
                        }}

                        // Ensure the Streamlit password eye toggle button has a clear aria-label
                        var wrapper = pInput.closest('[data-baseweb="input"]');
                        if (wrapper) {{
                            var eyeBtn = wrapper.querySelector('button');
                            if (eyeBtn) {{
                                var updateEyeLabel = function() {{
                                    var isHidden = pInput.getAttribute('type') === 'password';
                                    eyeBtn.setAttribute('aria-label', isHidden ? 'Show password' : 'Hide password');
                                }};
                                updateEyeLabel();
                                eyeBtn.addEventListener('click', function() {{
                                    setTimeout(updateEyeLabel, 10);
                                }});
                            }}
                        }}
                    }}

                    if ('{focus_target}' === 'password' && pInput) {{
                        pInput.focus();
                    }} else if ('{focus_target}' === 'username' && uInput && !uInput.value) {{
                        uInput.focus();
                    }}
                }} catch (e) {{}}
            }})();
        </script>
        """,
        height=0,
        width=0,
    )


def render_login_form(api_base_url: str) -> None:
    """Render the Sign In form inside the LoginCard."""
    # Clear password before widget instantiation if a previous 401 requested a reset
    if st.session_state.pop("_clear_login_password", False):
        st.session_state["login_password_input"] = ""

    focus_password = st.session_state.pop("_focus_login_password", False)
    username_err = st.session_state.pop("_login_username_err", "")
    password_err = st.session_state.pop("_login_password_err", "")
    form_error = st.session_state.pop("_login_form_error", "")

    st.markdown(
        clean_html(f"""
        <div class="login-form-header">
            <h1 class="login-form-title">{LOGIN_COPY["form_title"]}</h1>
            <p class="login-form-sub">{LOGIN_COPY["form_subtitle"]}</p>
        </div>
        """),
        unsafe_allow_html=True,
    )

    with st.form("admin_login_form", clear_on_submit=False):
        username = st.text_input(
            LOGIN_COPY["username_label"],
            placeholder=LOGIN_COPY["username_placeholder"],
            key="login_username_input",
        )
        if username_err:
            st.markdown(
                clean_html(f'<div id="username-error" class="field-error" role="alert">{username_err}</div>'),
                unsafe_allow_html=True,
            )

        password = render_password_input(
            label=LOGIN_COPY["password_label"],
            placeholder=LOGIN_COPY["password_placeholder"],
            key="login_password_input",
            error_text=password_err,
        )

        if form_error:
            st.markdown(
                clean_html(f'<div class="login-error-banner" role="alert">{form_error}</div>'),
                unsafe_allow_html=True,
            )

        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        submit = st.form_submit_button(
            LOGIN_COPY["submit_label"],
            type="primary",
            use_container_width=True,
            disabled=st.session_state.get("_login_submitting", False),
        )

    _inject_form_a11y(
        focus_password=focus_password,
        has_username_err=bool(username_err),
        has_password_err=bool(password_err),
    )

    if submit:
        u_clean = (username or "").strip()
        p_clean = (password or "").strip()

        has_err = False
        if not u_clean:
            st.session_state["_login_username_err"] = "Admin Username is required."
            has_err = True
        if not p_clean:
            st.session_state["_login_password_err"] = "Password is required."
            has_err = True

        if has_err:
            st.rerun()

        st.session_state["_login_submitting"] = True
        try:
            with st.spinner("Signing in..."):
                resp = requests.post(
                    f"{api_base_url}/auth/login",
                    json={"username": u_clean, "password": p_clean},
                    timeout=5,
                )
            if resp.status_code == 200:
                data = resp.json()
                st.session_state["authenticated"] = True
                st.session_state["username"] = data["user"]["username"]
                st.session_state["access_token"] = data["access_token"]
                st.session_state["user_info"] = data["user"]
                st.session_state["_login_submitting"] = False
                st.query_params.clear()
                st.rerun()
            elif resp.status_code == 401:
                st.session_state["_login_form_error"] = LOGIN_COPY["error_401"]
                st.session_state["_clear_login_password"] = True
                st.session_state["_focus_login_password"] = True
                st.session_state["_login_submitting"] = False
                st.rerun()
            else:
                msg = resp.json().get("message", LOGIN_COPY["error_401"])
                st.session_state["_login_form_error"] = msg
                st.session_state["_login_submitting"] = False
                st.rerun()
        except Exception:
            st.session_state["_login_form_error"] = LOGIN_COPY["error_network"]
            st.session_state["_login_submitting"] = False
            st.rerun()
