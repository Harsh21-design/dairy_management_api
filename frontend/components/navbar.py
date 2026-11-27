"""
Navbar component for My Dairy App.
Shared between Home and Admin Login pages.
"""

from content import BRAND_MONOGRAM, BRAND_NAME_MAIN, BRAND_NAME_ACCENT
from .theme_toggle import render_theme_toggle
from .utils import clean_html


def render_navbar(current_theme: str, is_login_view: bool = False) -> str:
    """Render the sticky responsive top navigation bar."""
    page_param = "admin/login" if is_login_view else ""
    theme_toggle_html = render_theme_toggle(current_theme, page_param=page_param)

    if is_login_view:
        action_html = (
            '<a href="?" target="_self" class="btn-secondary-nav" '
            'aria-label="Back to home page">Back</a>'
        )
        # On login page, navbar buttons stay on one row even on mobile
        header_class = "site-header site-header-compact"
        hamburger_html = ""
    else:
        action_html = (
            '<a href="?page=admin/login" target="_self" class="btn-primary-nav" '
            'aria-label="Open Admin Login">Admin Login</a>'
        )
        header_class = "site-header"
        hamburger_html = (
            '<input type="checkbox" id="nav-menu-toggle" class="nav-checkbox" aria-hidden="true" />'
            '<label for="nav-menu-toggle" class="nav-hamburger" role="button" tabindex="0" aria-label="Toggle navigation menu">'
            '<span class="hamburger-bar"></span>'
            '<span class="hamburger-bar"></span>'
            '<span class="hamburger-bar"></span>'
            '</label>'
        )

    return clean_html(f"""
    <header class="{header_class}">
        <div class="container nav-inner">
            <a href="?" target="_self" class="nav-brand" aria-label="My Dairy App Home">
                <span class="nav-logo-box" aria-hidden="true">{BRAND_MONOGRAM}</span>
                <span class="nav-brand-text">
                    {BRAND_NAME_MAIN} <span class="nav-brand-accent">{BRAND_NAME_ACCENT}</span>
                </span>
            </a>
            {hamburger_html}
            <nav class="nav-actions" aria-label="Primary navigation">
                {theme_toggle_html}
                {action_html}
            </nav>
        </div>
    </header>
    """)
