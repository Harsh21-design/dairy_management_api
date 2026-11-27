"""
FeatureGrid component for My Dairy App landing page.
"""

from content import FEATURES_HEADER, FEATURES_LIST
from .feature_card import render_feature_card
from .utils import clean_html


def render_feature_grid() -> str:
    """Render the 4-column responsive feature cards section."""
    cards_html = "".join(
        render_feature_card(
            letter=feat["letter"],
            tone=feat["tone"],
            title=feat["title"],
            description=feat["description"],
        )
        for feat in FEATURES_LIST
    )

    return clean_html(f"""
    <section id="features" class="features-section" aria-labelledby="features-heading">
        <div class="container">
            <div class="features-header">
                <h2 id="features-heading" class="features-heading">{FEATURES_HEADER["heading"]}</h2>
                <p class="features-subheading">{FEATURES_HEADER["subheading"]}</p>
            </div>
            <div class="features-grid">
                {cards_html}
            </div>
        </div>
    </section>
    """)
