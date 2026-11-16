"""
Cliniva-Inspired Executive Theme & Styling Engine for My Dairy App
Option A: Deep Forest Obsidian, Charcoal Glassmorphism, and Vibrant Neon Lime & Emerald Accents.
"""

def get_theme_css(theme: str = "dark") -> str:
    is_dark = (theme == "dark")

    if is_dark:
        bg_app = "#070D09"
        bg_main = "#0B140E"
        bg_surface = "#101D14"
        bg_surface_card = "linear-gradient(145deg, #122217 0%, #0C1710 100%)"
        bg_surface_alt = "#172A1D"
        border_color = "rgba(132, 204, 22, 0.16)"
        border_subtle = "#1F3826"
        border_glow = "rgba(132, 204, 22, 0.35)"
        
        text_primary = "#F4FAF5"
        text_secondary = "#A1B8A6"
        text_muted = "#607966"
        
        primary_color = "#84CC16"       # Neon Lime
        primary_hover = "#A3E635"
        primary_dark = "#070D09"
        accent_emerald = "#22C55E"
        primary_glow = "rgba(132, 204, 22, 0.22)"
        
        sidebar_bg = "linear-gradient(180deg, #060D08 0%, #0A160E 50%, #050A06 100%)"
        sidebar_border = "1px solid rgba(132, 204, 22, 0.15)"
        
        tab_bg = "#112015"
        tab_text = "#C5DAC9"
        tab_hover_bg = "#1A3021"
        
        metric_bg = "linear-gradient(145deg, #132418 0%, #0B160F 100%)"
        badge_bg = "rgba(132, 204, 22, 0.12)"
        badge_border = "rgba(132, 204, 22, 0.3)"
        badge_text = "#A3E635"
        
        input_bg = "#0C1710"
        input_border = "#1F3826"
    else:
        bg_app = "#F4F7F4"
        bg_main = "#F9FBF9"
        bg_surface = "#FFFFFF"
        bg_surface_card = "#FFFFFF"
        bg_surface_alt = "#EDF3EE"
        border_color = "#E1EBE2"
        border_subtle = "#CBDAD0"
        border_glow = "rgba(22, 163, 74, 0.3)"
        
        text_primary = "#0E1C12"
        text_secondary = "#465E4E"
        text_muted = "#718979"
        
        primary_color = "#16A34A"       # Forest Emerald
        primary_hover = "#15803D"
        primary_dark = "#FFFFFF"
        accent_emerald = "#22C55E"
        primary_glow = "rgba(22, 163, 74, 0.15)"
        
        sidebar_bg = "linear-gradient(180deg, #08120B 0%, #0D1C12 100%)"
        sidebar_border = "1px solid rgba(132, 204, 22, 0.2)"
        
        tab_bg = "#EDF3EE"
        tab_text = "#1B3022"
        tab_hover_bg = "#DEE9DF"
        
        metric_bg = "linear-gradient(145deg, #FFFFFF 0%, #F5F9F5 100%)"
        badge_bg = "#E8F5E9"
        badge_border = "#C8E6C9"
        badge_text = "#2E7D32"
        
        input_bg = "#FFFFFF"
        input_border = "#CBDAD0"

    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    /* Global App Container */
    header[data-testid="stHeader"] {{
        background-color: transparent !important;
        z-index: 10;
    }}

    .stApp {{
        background: {bg_app} !important;
        color: {text_primary} !important;
    }}

    .block-container {{
        padding-top: 1.8rem !important;
        padding-bottom: 3.5rem !important;
        max-width: 1280px;
    }}

    /* Custom Left Sidebar (Cliniva Forest Green) */
    [data-testid="stSidebar"] {{
        background: {sidebar_bg} !important;
        border-right: {sidebar_border} !important;
        box-shadow: 4px 0 24px rgba(0, 0, 0, 0.4);
    }}

    [data-testid="stSidebar"] hr {{
        border-color: rgba(132, 204, 22, 0.15) !important;
    }}

    /* Typography */
    h1, h2, h3, h4, h5, h6 {{
        color: {text_primary} !important;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        letter-spacing: -0.5px;
    }}

    p, span, label {{
        color: {text_secondary};
    }}

    /* Brand Logo in Sidebar */
    .brand-logo-container {{
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 4px 18px 4px;
        border-bottom: 1px solid rgba(132, 204, 22, 0.15);
        margin-bottom: 16px;
    }}

    .brand-logo-icon {{
        width: 38px;
        height: 38px;
        background: linear-gradient(135deg, #84CC16 0%, #16A34A 100%);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.25rem;
        box-shadow: 0 4px 14px rgba(132, 204, 22, 0.35);
    }}

    .brand-logo-title {{
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.45rem;
        font-weight: 700;
        color: #F4FAF5 !important;
        letter-spacing: -0.5px;
    }}

    .brand-logo-title span {{
        color: #84CC16 !important;
    }}

    /* Top Search & Actions Bar */
    .top-action-bar {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: {bg_surface};
        border: 1px solid {border_color};
        border-radius: 16px;
        padding: 10px 18px;
        margin-bottom: 24px;
        box-shadow: 0 4px 18px rgba(0, 0, 0, {"0.3" if is_dark else "0.04"});
    }}

    /* Badges */
    .hero-badge {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 5px 14px;
        background: {badge_bg};
        border: 1px solid {badge_border};
        border-radius: 9999px;
        color: {badge_text};
        font-size: 0.82rem;
        font-weight: 600;
        margin-bottom: 12px;
    }}

    .shift-badge-active {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 5px 12px;
        background: rgba(132, 204, 22, 0.15);
        border: 1px solid rgba(132, 204, 22, 0.4);
        border-radius: 8px;
        color: #84CC16;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.3px;
    }}

    /* 4 Hero KPI Cards (Row 1) */
    .kpi-card {{
        background: {bg_surface_card};
        border: 1px solid {border_color};
        border-radius: 18px;
        padding: 20px 22px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 6px 20px rgba(0, 0, 0, {"0.4" if is_dark else "0.05"});
        transition: transform 0.25s ease, border-color 0.25s ease;
        margin-bottom: 16px;
    }}

    .kpi-card:hover {{
        transform: translateY(-3px);
        border-color: {primary_color};
        box-shadow: 0 12px 30px {primary_glow};
    }}

    .kpi-header {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 8px;
    }}

    .kpi-title {{
        font-size: 0.85rem;
        font-weight: 600;
        color: {text_secondary};
        text-transform: capitalize;
        display: flex;
        align-items: center;
        gap: 6px;
    }}

    .kpi-body {{
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        margin-top: 6px;
    }}

    .kpi-value {{
        font-size: 2.15rem;
        font-weight: 800;
        color: {text_primary};
        font-family: 'Space Grotesk', sans-serif;
        line-height: 1;
    }}

    /* Mini Glowing Bar Sparkline inside KPI Cards */
    .mini-chart-container {{
        display: flex;
        align-items: flex-end;
        gap: 3px;
        height: 38px;
        padding-bottom: 2px;
    }}

    .mini-bar {{
        width: 6px;
        border-radius: 3px 3px 0 0;
        background: linear-gradient(180deg, #84CC16 0%, #16A34A 100%);
        opacity: 0.85;
        transition: height 0.3s ease;
    }}

    .mini-bar:hover {{
        opacity: 1;
        background: #A3E635;
    }}

    /* Standard SaaS Content Cards */
    .saas-card {{
        background: {bg_surface_card};
        border: 1px solid {border_color};
        border-radius: 18px;
        padding: 22px;
        box-shadow: 0 4px 18px rgba(0, 0, 0, {"0.35" if is_dark else "0.04"});
        height: 100%;
        margin-bottom: 16px;
    }}

    .saas-card:hover {{
        border-color: {border_glow};
    }}

    /* AI Smart Insights Card */
    .insight-item {{
        display: flex;
        align-items: flex-start;
        gap: 12px;
        padding: 12px 14px;
        background: {bg_surface_alt};
        border: 1px solid {border_color};
        border-radius: 12px;
        margin-bottom: 10px;
        transition: all 0.2s ease;
    }}

    .insight-item:hover {{
        border-color: {primary_color};
        transform: translateX(3px);
    }}

    .insight-icon {{
        width: 28px;
        height: 28px;
        border-radius: 8px;
        background: rgba(132, 204, 22, 0.15);
        display: flex;
        align-items: center;
        justify-content: center;
        color: #84CC16;
        font-size: 0.9rem;
        flex-shrink: 0;
    }}

    .insight-text {{
        font-size: 0.88rem;
        line-height: 1.45;
        color: {text_primary};
    }}

    /* Schedule / Timeline Row */
    .schedule-item {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 12px 14px;
        background: {bg_surface_alt};
        border: 1px solid {border_color};
        border-radius: 12px;
        margin-bottom: 10px;
    }}

    .schedule-time {{
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 0.95rem;
        color: {text_primary};
    }}

    .schedule-pill-active {{
        background: linear-gradient(135deg, #84CC16 0%, #22C55E 100%);
        color: #070D09;
        font-weight: 700;
        font-size: 0.8rem;
        padding: 4px 12px;
        border-radius: 9999px;
    }}

    .schedule-pill-pending {{
        background: rgba(148, 163, 184, 0.15);
        color: {text_secondary};
        font-weight: 600;
        font-size: 0.8rem;
        padding: 4px 12px;
        border-radius: 9999px;
    }}

    /* Buttons */
    .stButton > button {{
        border-radius: 10px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        height: 40px !important;
    }}

    button[kind="secondary"],
    .stButton > button:not([kind="primary"]) {{
        background-color: {bg_surface} !important;
        color: {text_primary} !important;
        border: 1.5px solid {border_subtle} !important;
        box-shadow: 0 2px 4px rgba(0, 0, 0, {"0.2" if is_dark else "0.04"}) !important;
    }}

    button[kind="secondary"]:hover,
    .stButton > button:not([kind="primary"]):hover {{
        background-color: {bg_surface_alt} !important;
        color: {text_primary} !important;
        border-color: {primary_color} !important;
    }}

    button[kind="primary"],
    .stButton > button[kind="primary"] {{
        background: linear-gradient(135deg, #84CC16 0%, #16A34A 100%) !important;
        color: #070D09 !important;
        font-weight: 700 !important;
        border: none !important;
        box-shadow: 0 4px 14px rgba(132, 204, 22, 0.3) !important;
    }}

    button[kind="primary"]:hover,
    .stButton > button[kind="primary"]:hover {{
        background: linear-gradient(135deg, #A3E635 0%, #22C55E 100%) !important;
        box-shadow: 0 6px 18px rgba(132, 204, 22, 0.45) !important;
    }}

    /* High-Contrast Tabs */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px !important;
        border-bottom: 2px solid {border_color} !important;
        padding-bottom: 6px !important;
        background: transparent !important;
    }}

    .stTabs [data-baseweb="tab"] {{
        height: 42px !important;
        border-radius: 8px 8px 0 0 !important;
        padding: 6px 18px !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
        color: {tab_text} !important;
        background-color: {tab_bg} !important;
        border: 1px solid {border_subtle} !important;
        border-bottom: none !important;
        opacity: 1 !important;
    }}

    .stTabs [data-baseweb="tab"]:hover {{
        background-color: {tab_hover_bg} !important;
        color: {text_primary} !important;
    }}

    .stTabs [aria-selected="true"] {{
        background: linear-gradient(135deg, #84CC16 0%, #16A34A 100%) !important;
        color: #070D09 !important;
        border-color: #84CC16 !important;
    }}

    .stTabs [data-baseweb="tab"] div,
    .stTabs [data-baseweb="tab"] p,
    .stTabs [data-baseweb="tab"] span {{
        color: inherit !important;
        font-weight: 700 !important;
    }}

    /* Form Inputs */
    input, textarea, select {{
        color: {text_primary} !important;
        background-color: {input_bg} !important;
        border: 1px solid {input_border} !important;
        border-radius: 8px !important;
    }}

    input:focus, textarea:focus, select:focus {{
        border-color: {primary_color} !important;
        box-shadow: 0 0 0 1px {primary_color} !important;
    }}

    /* Modern Login Container */
    .login-container {{
        background: {bg_surface_card};
        border: 1px solid {border_color};
        border-radius: 22px;
        padding: 34px 30px;
        box-shadow: 0 20px 45px rgba(0, 0, 0, {"0.5" if is_dark else "0.08"});
    }}

    /* Dataframe Table Wrapper */
    [data-testid="stDataFrame"] {{
        border: 1px solid {border_color};
        border-radius: 14px;
        overflow: hidden;
    }}

    /* Hide standard Streamlit chrome */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
</style>
"""


def render_mini_sparkline(heights=(15, 24, 18, 32, 22, 38, 28, 42)):
    """Render an HTML/CSS mini sparkline bar chart inside KPI cards"""
    bars = "".join(f'<div class="mini-bar" style="height: {h}px;"></div>' for h in heights)
    return f'<div class="mini-chart-container">{bars}</div>'
