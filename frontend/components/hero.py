"""
Hero component for My Dairy App landing page.
"""

from content import HERO_COPY
from .utils import clean_html


def render_hero() -> str:
    """Render the centered hero section with badge, 2-line headline, subtext, and CTAs."""
    return clean_html(f"""
    <section class="hero-section" aria-labelledby="hero-heading">
        <div class="container hero-inner">
            <div class="hero-pill">{HERO_COPY["badge"]}</div>
            <h1 id="hero-heading" class="hero-title">
                <span class="hero-title-line">{HERO_COPY["headline_line_1"]}</span>
                <span class="hero-title-line">
                    {HERO_COPY["headline_line_2_prefix"]}<span class="hero-accent">{HERO_COPY["headline_line_2_accent"]}</span>
                </span>
            </h1>
            <p class="hero-subtext">{HERO_COPY["subtext"]}</p>
            <div class="hero-actions">
                <a href="{HERO_COPY["primary_href"]}" target="_self" class="btn-primary-hero">
                    {HERO_COPY["primary_cta"]}
                </a>
                <a href="{HERO_COPY["secondary_href"]}" class="btn-secondary-hero">
                    {HERO_COPY["secondary_cta"]}
                </a>
            </div>
        </div>
    </section>
    """)
