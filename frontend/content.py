"""
Centralized copy & configuration for My Dairy App landing page.
Edit this file to update headlines, stats, feature cards, or footer text.
"""

BRAND_NAME_MAIN = "My Dairy"
BRAND_NAME_ACCENT = "App"
BRAND_MONOGRAM = "M"

HERO_COPY = {
    "badge": "Designed for Modern Dairy Businesses",
    "headline_line_1": "Run Your Dairy.",
    "headline_line_2_prefix": "Know Every Litre. ",
    "headline_line_2_accent": "Every Rupee.",
    "subtext": (
        "Replace manual paper registers with a smart digital dairy system. "
        "Track milk deliveries, manage customer accounts, and generate "
        "monthly invoices in seconds — not hours."
    ),
    "primary_cta": "Open Admin Portal",
    "primary_href": "?page=admin/login",
    "secondary_cta": "See Features",
    "secondary_href": "#features",
}

STATS_ITEMS = [
    {"value": "150+", "label": "Customers Managed"},
    {"value": "50K+", "label": "Milk Entries Logged"},
    {"value": "99.9%", "label": "Uptime Reliability"},
    {"value": "1-Click", "label": "Monthly Invoice"},
]

FEATURES_HEADER = {
    "heading": "Everything your dairy operation needs",
    "subheading": "Four core workflows, one clean dashboard.",
}

FEATURES_LIST = [
    {
        "letter": "M",
        "tone": "green",
        "title": "Shift-Wise Milk Logging",
        "description": (
            "Log morning & evening quantities per customer with automatic rate "
            "calculation. No more manual sums."
        ),
    },
    {
        "letter": "P",
        "tone": "green",
        "title": "Customer Passbook",
        "description": (
            "Every customer gets a live balance ledger. Opening balance, dues, "
            "and payments tracked in real time."
        ),
    },
    {
        "letter": "I",
        "tone": "blue",
        "title": "1-Click Monthly Invoice",
        "description": (
            "Month-end billing in seconds. All 30 days aggregated, dues carried "
            "forward, net payable shown clearly."
        ),
    },
    {
        "letter": "R",
        "tone": "yellow",
        "title": "Payment Reconciliation",
        "description": (
            "Record cash and UPI payments instantly. Outstanding balances update "
            "automatically after every entry."
        ),
    },
]

FOOTER_COPY = {
    "copyright": "© 2026 My Dairy App",
    "tagline": "Built for dairy owners who value clarity and speed.",
}

LOGIN_COPY = {
    "brand_headline_1": "Every litre tracked.",
    "brand_headline_2": "Every rupee accounted.",
    "brand_bullets": [
        "Morning & Evening shift milk logging",
        "Instant customer passbook & balance",
        "1-click monthly invoices & reports",
    ],
    "form_title": "Sign In",
    "form_subtitle": "Enter your administrator credentials below.",
    "username_label": "Admin Username",
    "username_placeholder": "admin",
    "password_label": "Password",
    "password_placeholder": "Enter your password",
    "submit_label": "Sign In",
    "error_401": "Invalid username or password.",
    "error_network": "Could not reach the server. Please try again.",
}

# ────────────────────────────────────────────────────
# Dashboard Configuration & Thresholds
# ────────────────────────────────────────────────────
SHIFT_CUTOFF_HOUR = 14          # Hour (24h) separating Morning Shift (<14) from Evening Shift (>=14)
SURGE_THRESHOLD_PCT = 10.0      # % above 7-day morning average to trigger Morning Surge alert
OVERDUE_DAYS_THRESHOLD = 20     # Days without payment to flag an Overdue Account
DISABLE_MOTION = False          # Set True (or pass ?motion=off) to disable animations for testing

DASHBOARD_COPY = {
    "title": "Dashboard",
    "subtitle": "Live operations overview — milk supply, customers, revenue, and outstanding dues.",
    "default_admin_name": "Dairy Master Admin",
    "recent_title": "Recent Activity",
    "recent_subtitle": "Last 10 milk supply entries across all customers.",
    "recent_empty": "No entries logged yet.",
    "insights_title": "Smart Insights",
    "insights_subtitle": "Automated operational alerts",
    "insights_empty": "No alerts right now.",
}
