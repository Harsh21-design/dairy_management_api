"""
Modular UI components for My Dairy App.
"""

from .theme_toggle import render_theme_toggle, sync_theme_storage
from .navbar import render_navbar
from .hero import render_hero
from .stats_strip import render_stats_strip
from .feature_card import render_feature_card
from .feature_grid import render_feature_grid
from .footer import render_footer
from .brand_panel import render_brand_panel
from .password_input import render_password_input
from .login_form import render_login_form
from .login_card import render_login_card
from .login_page import render_login_page
from .dashboard_data import fetch_endpoint_cached, compute_dashboard_metrics, format_inr
from .dashboard_header import render_dashboard_header
from .kpi_cards import render_kpi_cards
from .product_donut import render_product_donut
from .shift_schedule import render_shift_schedule
from .smart_insights import render_smart_insights
from .recent_activity import render_recent_activity
from .data_table import render_data_table
from .tabs import render_tabs
from .states import render_empty_state, render_error_card, render_skeleton
from .formatters import (
    MILK_ENTRY_COLUMNS,
    CUSTOMER_COLUMNS,
    PRODUCT_COLUMNS,
    PAYMENT_COLUMNS,
    format_inr,
    format_liters,
    format_date_short,
    format_datetime_short,
)

__all__ = [
    "render_theme_toggle",
    "sync_theme_storage",
    "render_navbar",
    "render_hero",
    "render_stats_strip",
    "render_feature_card",
    "render_feature_grid",
    "render_footer",
    "render_brand_panel",
    "render_password_input",
    "render_login_form",
    "render_login_card",
    "render_login_page",
    "fetch_endpoint_cached",
    "compute_dashboard_metrics",
    "format_inr",
    "render_dashboard_header",
    "render_kpi_cards",
    "render_product_donut",
    "render_shift_schedule",
    "render_smart_insights",
    "render_recent_activity",
]
