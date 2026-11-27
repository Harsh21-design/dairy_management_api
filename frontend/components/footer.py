"""
Footer component for My Dairy App landing page.
"""

from content import FOOTER_COPY
from .utils import clean_html


def render_footer() -> str:
    """Render minimal centered footer."""
    return clean_html(f"""
    <footer class="site-footer">
        <div class="container footer-inner">
            <p class="footer-copyright">{FOOTER_COPY["copyright"]}</p>
            <p class="footer-tagline">{FOOTER_COPY["tagline"]}</p>
        </div>
    </footer>
    """)
