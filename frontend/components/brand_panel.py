"""
BrandPanel component for the Admin Login Card.
Always renders with a dark green gradient surface in both light and dark modes.
"""

from content import BRAND_MONOGRAM, BRAND_NAME_MAIN, BRAND_NAME_ACCENT, LOGIN_COPY
from .utils import clean_html


def render_brand_panel() -> str:
    """Render the top dark-green brand section inside LoginCard."""
    bullets_html = "".join(
        f'<li class="brand-bullet-item">'
        f'<span class="brand-bullet-dot" aria-hidden="true"></span>'
        f'<span>{item}</span>'
        f'</li>'
        for item in LOGIN_COPY["brand_bullets"]
    )

    return clean_html(f"""
    <div class="brand-panel">
        <div class="brand-panel-badge">
            <span class="brand-panel-logo" aria-hidden="true">{BRAND_MONOGRAM}</span>
            <span class="brand-panel-name">{BRAND_NAME_MAIN} <span class="brand-panel-accent">{BRAND_NAME_ACCENT}</span></span>
        </div>
        <h2 class="brand-panel-headline">
            <span class="brand-panel-line">{LOGIN_COPY["brand_headline_1"]}</span>
            <span class="brand-panel-line brand-panel-accent">{LOGIN_COPY["brand_headline_2"]}</span>
        </h2>
        <ul class="brand-panel-bullets">
            {bullets_html}
        </ul>
    </div>
    """)
