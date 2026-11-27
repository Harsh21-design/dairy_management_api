"""
FeatureCard component for My Dairy App landing page.
"""

from .utils import clean_html


def render_feature_card(letter: str, tone: str, title: str, description: str) -> str:
    """Render a single feature card using semantic token classes (tone: green | blue | yellow)."""
    return clean_html(f"""
    <article class="feature-card">
        <div class="feature-icon feature-icon-{tone}" aria-hidden="true">{letter}</div>
        <h3 class="feature-card-title">{title}</h3>
        <p class="feature-card-desc">{description}</p>
    </article>
    """)
