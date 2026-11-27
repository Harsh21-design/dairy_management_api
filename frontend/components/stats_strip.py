"""
StatsStrip component for My Dairy App landing page.
"""

from content import STATS_ITEMS
from .utils import clean_html


def render_stats_strip() -> str:
    """Render 4 key metrics separated by vertical dividers, stacking to 2x2 on mobile."""
    items_html = "".join(
        f'<div class="stat-cell">'
        f'<div class="stat-value">{item["value"]}</div>'
        f'<div class="stat-label">{item["label"]}</div>'
        f'</div>'
        for item in STATS_ITEMS
    )

    return clean_html(f"""
    <section class="stats-section" aria-label="Platform statistics">
        <div class="container">
            <div class="stats-grid">
                {items_html}
            </div>
        </div>
    </section>
    """)
