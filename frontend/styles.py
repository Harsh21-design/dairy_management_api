"""
My Dairy App — Design Token System & Responsive Theme Engine
All colors are defined as CSS custom properties (tokens) so light and dark modes share one system.
Edit the token values in :root (light) and .theme-dark (dark) below to customize colors.
"""


def get_theme_css(theme: str = "dark", is_landing_home: bool = False, is_login_page: bool = False, disable_motion: bool = False) -> str:
    is_dark = (theme == "dark")
    is_public_canvas = is_landing_home or is_login_page

    # Token values switched cleanly at the root token layer
    if is_dark:
        token_overrides = """
        --color-bg:               #08100B;
        --color-surface:          #0F1C14;
        --color-surface-elevated: #14261B;
        --color-surface-alt:      #162A1D;
        --color-text-primary:     #F3F7F4;
        --color-text-secondary:   #B2C2B6;
        --color-text-muted:       #8A9F90;
        --color-border:           rgba(107, 196, 43, 0.18);
        --color-border-subtle:    #243E2D;
        --color-border-hover:     rgba(107, 196, 43, 0.55);

        --color-primary:          #6BC42B;
        --color-primary-hover:    #7ED43E;
        --color-primary-contrast: #061008;
        --color-primary-soft:     rgba(107, 196, 43, 0.12);
        --color-primary-border:   rgba(107, 196, 43, 0.32);

        --color-brand-panel-bg:   linear-gradient(160deg, #060D08 0%, #0D1B12 100%);
        --color-brand-panel-text: #F3F7F4;
        --color-brand-panel-muted:#A8BCB0;

        --color-accent-green:     #6BC42B;
        --color-accent-green-bg:  rgba(107, 196, 43, 0.16);
        --color-accent-blue:      #38BDF8;
        --color-accent-blue-bg:   rgba(56, 189, 248, 0.16);
        --color-accent-yellow:    #EAB308;
        --color-accent-yellow-bg: rgba(234, 179, 8, 0.16);
        --color-danger:           #F87171;
        --color-danger-bg:        rgba(239, 68, 68, 0.12);
        --color-danger-border:    rgba(239, 68, 68, 0.35);

        --color-nav-bg:           rgba(8, 16, 11, 0.90);
        --color-sidebar-bg:       linear-gradient(180deg, #060D08 0%, #0A160E 100%);
        --color-input-bg:         #15251B;
        --color-table-header-bg:  #162A1D;
        --color-table-header-text:#B6C7BA;
        --color-zebra-tint:       rgba(107, 196, 43, 0.03);
        --color-row-hover:        rgba(107, 196, 43, 0.08);
        --color-skeleton-base:    #132218;
        --color-skeleton-shine:   rgba(107, 196, 43, 0.08);
        --shadow-card:            0 10px 32px rgba(0, 0, 0, 0.50), 0 0 28px rgba(107, 196, 43, 0.08);
        --shadow-card-hover:      0 14px 36px rgba(0, 0, 0, 0.55), 0 0 32px rgba(107, 196, 43, 0.16);
        --shadow-btn-primary:     0 4px 16px rgba(107, 196, 43, 0.30);
        --shadow-btn-hover:       0 6px 22px rgba(107, 196, 43, 0.45);
        """
    else:
        token_overrides = """
        --color-bg:               #F8FAF8;
        --color-surface:          #FFFFFF;
        --color-surface-elevated: #FFFFFF;
        --color-surface-alt:      #EEF4EF;
        --color-text-primary:     #0F172A;
        --color-text-secondary:   #374151;
        --color-text-muted:       #64748B;
        --color-border:           #E2E8E4;
        --color-border-subtle:    #CBD5CE;
        --color-border-hover:     #6BC42B;

        --color-primary:          #6BC42B;
        --color-primary-hover:    #5CB020;
        --color-primary-contrast: #061008;
        --color-primary-soft:     #ECF7E4;
        --color-primary-border:   #C5E8AD;

        --color-brand-panel-bg:   linear-gradient(160deg, #07120B 0%, #0E1F14 100%);
        --color-brand-panel-text: #F3F7F4;
        --color-brand-panel-muted:#B2C2B6;

        --color-accent-green:     #2E7D1E;
        --color-accent-green-bg:  #E6F6DB;
        --color-accent-blue:      #0284C7;
        --color-accent-blue-bg:   #E0F2FE;
        --color-accent-yellow:    #B45309;
        --color-accent-yellow-bg: #FEF3C7;
        --color-danger:           #DC2626;
        --color-danger-bg:        #FEF2F2;
        --color-danger-border:    #FECACA;

        --color-nav-bg:           rgba(248, 250, 248, 0.92);
        --color-sidebar-bg:       linear-gradient(180deg, #08120B 0%, #0D1C12 100%);
        --color-input-bg:         #FFFFFF;
        --color-table-header-bg:  #F1F5F2;
        --color-table-header-text:#334155;
        --color-zebra-tint:       rgba(15, 23, 42, 0.025);
        --color-row-hover:        rgba(107, 196, 43, 0.07);
        --color-skeleton-base:    #E8EFE9;
        --color-skeleton-shine:   rgba(255, 255, 255, 0.65);
        --shadow-card:            0 8px 28px rgba(15, 23, 42, 0.06);
        --shadow-card-hover:      0 12px 28px rgba(15, 23, 42, 0.09);
        --shadow-btn-primary:     0 4px 14px rgba(107, 196, 43, 0.25);
        --shadow-btn-hover:       0 6px 20px rgba(107, 196, 43, 0.38);
        """

    landing_container_css = """
    header[data-testid="stHeader"] { display: none !important; }
    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }
    section[data-testid="stMain"] > div {
        padding: 0 !important;
    }
    """ if is_public_canvas else """
    header[data-testid="stHeader"] { background: transparent !important; z-index: 10; }
    .block-container {
        padding-top: 1.4rem !important;
        padding-bottom: 4rem !important;
        max-width: 1280px;
    }
    """

    login_card_css = """
    .login-page-main {
        padding: 8px 0 40px 0;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        max-width: 432px !important;
        width: calc(100% - 32px) !important;
        margin: 36px auto 56px auto !important;
        padding: 0 !important;
        border-radius: var(--radius-lg) !important;
        background: var(--color-surface) !important;
        border: 1px solid var(--color-border) !important;
        box-shadow: var(--shadow-card) !important;
        overflow: hidden !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] > div {
        gap: 0 !important;
        padding: 0 !important;
    }

    .brand-panel {
        background: var(--color-brand-panel-bg);
        padding: 28px 28px 24px 28px;
        color: var(--color-brand-panel-text);
    }

    .brand-panel-badge {
        display: inline-flex;
        align-items: center;
        gap: 9px;
        margin-bottom: 18px;
    }

    .brand-panel-logo {
        width: 30px;
        height: 30px;
        border-radius: 8px;
        background: var(--color-primary);
        color: var(--color-primary-contrast);
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 0.9rem;
    }

    .brand-panel-name {
        font-size: 1.05rem;
        font-weight: 700;
        color: var(--color-brand-panel-text) !important;
    }

    .brand-panel-accent {
        color: var(--color-primary) !important;
    }

    .brand-panel-headline {
        font-size: clamp(1.25rem, 3vw, 1.45rem);
        font-weight: 800;
        line-height: 1.3;
        margin: 0 0 16px 0;
        color: var(--color-brand-panel-text) !important;
    }

    .brand-panel-line {
        display: block;
    }

    .brand-panel-bullets {
        list-style: none;
        padding: 0;
        margin: 0;
        display: flex;
        flex-direction: column;
        gap: 8px;
    }

    .brand-bullet-item {
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 0.85rem;
        color: var(--color-brand-panel-muted);
    }

    .brand-bullet-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--color-primary);
        flex-shrink: 0;
    }

    .login-card-divider {
        height: 1px;
        width: 100%;
        background: var(--color-border);
    }

    .login-form-header {
        padding: 24px 28px 8px 28px;
        background: var(--color-surface);
    }

    .login-form-title {
        font-size: 1.35rem;
        font-weight: 800;
        color: var(--color-text-primary) !important;
        margin: 0 0 4px 0;
    }

    .login-form-sub {
        font-size: 0.875rem;
        color: var(--color-text-muted) !important;
        margin: 0;
    }

    div[data-testid="stForm"] {
        border: none !important;
        padding: 8px 28px 28px 28px !important;
        background: var(--color-surface) !important;
        box-shadow: none !important;
        border-radius: 0 !important;
        margin: 0 !important;
    }

    .field-error {
        font-size: 0.8rem;
        font-weight: 500;
        color: var(--color-danger);
        margin: -6px 0 10px 2px;
    }

    .login-error-banner {
        background: var(--color-danger-bg);
        border: 1px solid var(--color-danger-border);
        color: var(--color-danger);
        border-radius: 10px;
        padding: 10px 14px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 4px 0 8px 0;
    }
    """ if is_login_page else ""

    return f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {{
        --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        --radius-md: 12px;
        --radius-lg: 16px;
        --radius-xl: 12px;
        --container-max: 1100px;

        /* Motion Tokens */
        --dur-fast:   150ms;
        --dur-normal: 250ms;
        --dur-slow:   300ms;
        --dur-chart:  400ms;
        --ease-enter: cubic-bezier(0.2, 0.8, 0.2, 1);
        --ease-exit:  cubic-bezier(0.4, 0, 1, 1);

        {token_overrides}
    }}

    html {{
        scroll-behavior: smooth;
        overflow-x: hidden;
    }}

    html, body, [class*="css"] {{
        font-family: var(--font-sans);
    }}

    #MainMenu {{ visibility: hidden; }}
    footer {{ visibility: hidden; }}

    .stApp {{
        background: var(--color-bg) !important;
        color: var(--color-text-primary) !important;
        overflow-x: hidden;
    }}

    {landing_container_css}
    {login_card_css}

    h1, h2, h3, h4, h5, h6 {{
        color: var(--color-text-primary) !important;
        font-family: var(--font-sans);
        font-weight: 700;
        letter-spacing: -0.025em;
    }}

    p, span, label {{
        color: var(--color-text-secondary);
    }}

    /* Visible focus states for accessibility */
    a:focus-visible,
    button:focus-visible,
    label[for="nav-menu-toggle"]:focus-visible {{
        outline: 2px solid var(--color-primary) !important;
        outline-offset: 3px !important;
    }}

    /* ─── Shared Layout Container ─── */
    .container {{
        width: 100%;
        max-width: var(--container-max);
        margin: 0 auto;
        padding: 0 24px;
        box-sizing: border-box;
    }}

    /* ─── Sticky Navbar ─── */
    .site-header {{
        position: sticky;
        top: 0;
        z-index: 100;
        background: var(--color-nav-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-bottom: 1px solid var(--color-border);
    }}

    .nav-inner {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        min-height: 70px;
        position: relative;
        flex-wrap: wrap;
        gap: 12px;
    }}

    .nav-brand {{
        display: inline-flex;
        align-items: center;
        gap: 10px;
        text-decoration: none !important;
    }}

    .nav-logo-box {{
        width: 36px;
        height: 36px;
        border-radius: 10px;
        background: var(--color-primary);
        color: var(--color-primary-contrast);
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 1.05rem;
        box-shadow: var(--shadow-btn-primary);
    }}

    .nav-brand-text {{
        font-size: 1.25rem;
        font-weight: 700;
        color: var(--color-text-primary) !important;
        letter-spacing: -0.02em;
    }}

    .nav-brand-accent {{
        color: var(--color-primary) !important;
    }}

    .nav-actions {{
        display: flex;
        align-items: center;
        gap: 12px;
    }}

    .btn-theme-toggle {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        height: 38px;
        padding: 0 16px;
        border-radius: var(--radius-md);
        border: 1px solid var(--color-border-subtle);
        background: var(--color-surface);
        color: var(--color-text-primary) !important;
        font-size: 0.875rem;
        font-weight: 600;
        text-decoration: none !important;
        transition: border-color 0.2s ease, background-color 0.2s ease;
    }}

    .btn-theme-toggle:hover {{
        border-color: var(--color-primary);
        background: var(--color-surface-alt);
    }}

    .btn-primary-nav,
    .btn-primary-hero {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background: var(--color-primary);
        color: var(--color-primary-contrast) !important;
        font-weight: 700;
        text-decoration: none !important;
        border-radius: var(--radius-md);
        box-shadow: var(--shadow-btn-primary);
        transition: background-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
    }}

    .btn-primary-nav {{
        height: 38px;
        padding: 0 18px;
        font-size: 0.875rem;
    }}

    .btn-primary-nav:hover,
    .btn-primary-hero:hover {{
        background: var(--color-primary-hover);
        color: var(--color-primary-contrast) !important;
        box-shadow: var(--shadow-btn-hover);
        transform: translateY(-1px);
    }}

    .btn-secondary-nav {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        height: 38px;
        padding: 0 16px;
        border-radius: var(--radius-md);
        border: 1px solid var(--color-border-subtle);
        background: var(--color-surface);
        color: var(--color-text-primary) !important;
        font-size: 0.875rem;
        font-weight: 600;
        text-decoration: none !important;
    }}

    /* Mobile Hamburger Menu */
    .nav-checkbox {{
        display: none;
    }}

    .nav-hamburger {{
        display: none;
        flex-direction: column;
        justify-content: center;
        gap: 5px;
        width: 40px;
        height: 40px;
        padding: 8px;
        border-radius: 10px;
        border: 1px solid var(--color-border-subtle);
        background: var(--color-surface);
        cursor: pointer;
        box-sizing: border-box;
    }}

    .hamburger-bar {{
        width: 100%;
        height: 2px;
        background: var(--color-text-primary);
        border-radius: 2px;
        display: block;
    }}

    /* ─── Hero Section ─── */
    .hero-section {{
        padding: 80px 0 56px 0;
        text-align: center;
    }}

    .hero-inner {{
        display: flex;
        flex-direction: column;
        align-items: center;
    }}

    .hero-pill {{
        display: inline-flex;
        align-items: center;
        padding: 6px 16px;
        border-radius: 9999px;
        background: var(--color-primary-soft);
        border: 1px solid var(--color-primary-border);
        color: var(--color-primary);
        font-size: 0.82rem;
        font-weight: 600;
        margin-bottom: 24px;
    }}

    .hero-title {{
        font-size: clamp(2.1rem, 5vw, 3.5rem);
        font-weight: 800;
        line-height: 1.12;
        letter-spacing: -0.03em;
        color: var(--color-text-primary) !important;
        margin: 0 0 20px 0;
    }}

    .hero-title-line {{
        display: block;
        color: var(--color-text-primary) !important;
    }}

    .hero-accent {{
        color: var(--color-primary) !important;
    }}

    .hero-subtext {{
        font-size: 1.075rem;
        line-height: 1.65;
        color: var(--color-text-muted) !important;
        max-width: 600px;
        margin: 0 0 34px 0;
    }}

    .hero-actions {{
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 14px;
        flex-wrap: wrap;
    }}

    .btn-primary-hero {{
        padding: 13px 26px;
        font-size: 0.95rem;
    }}

    .btn-secondary-hero {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 12px 26px;
        font-size: 0.95rem;
        font-weight: 600;
        border-radius: var(--radius-md);
        border: 1.5px solid var(--color-border-subtle);
        background: transparent;
        color: var(--color-text-primary) !important;
        text-decoration: none !important;
        transition: border-color 0.2s ease, background-color 0.2s ease;
    }}

    .btn-secondary-hero:hover {{
        border-color: var(--color-primary);
        background: var(--color-primary-soft);
    }}

    /* ─── Stats Strip ─── */
    .stats-section {{
        padding: 12px 0 40px 0;
    }}

    .stats-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        border-top: 1px solid var(--color-border);
        border-bottom: 1px solid var(--color-border);
        padding: 28px 0;
    }}

    .stat-cell {{
        text-align: center;
        padding: 8px 16px;
        border-right: 1px solid var(--color-border);
    }}

    .stat-cell:last-child {{
        border-right: none;
    }}

    .stat-value {{
        font-size: 1.85rem;
        font-weight: 800;
        color: var(--color-text-primary);
        letter-spacing: -0.02em;
        line-height: 1.2;
        margin-bottom: 4px;
    }}

    .stat-label {{
        font-size: 0.85rem;
        color: var(--color-text-muted);
        font-weight: 500;
    }}

    /* ─── Features Section ─── */
    .features-section {{
        padding: 56px 0 72px 0;
    }}

    .features-header {{
        text-align: center;
        margin-bottom: 40px;
    }}

    .features-heading {{
        font-size: clamp(1.5rem, 3vw, 2rem);
        font-weight: 800;
        color: var(--color-text-primary) !important;
        margin: 0 0 8px 0;
    }}

    .features-subheading {{
        font-size: 0.98rem;
        color: var(--color-text-muted) !important;
        margin: 0;
    }}

    .features-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 20px;
    }}

    .feature-card {{
        background: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-lg);
        padding: 24px;
        box-shadow: var(--shadow-card);
        transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
    }}

    .feature-card:hover {{
        transform: translateY(-4px);
        border-color: var(--color-border-hover);
        box-shadow: var(--shadow-card-hover);
    }}

    .feature-icon {{
        width: 44px;
        height: 44px;
        border-radius: var(--radius-md);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 1.05rem;
        margin-bottom: 18px;
    }}

    .feature-icon-green {{
        background: var(--color-accent-green-bg);
        color: var(--color-accent-green);
    }}

    .feature-icon-blue {{
        background: var(--color-accent-blue-bg);
        color: var(--color-accent-blue);
    }}

    .feature-icon-yellow {{
        background: var(--color-accent-yellow-bg);
        color: var(--color-accent-yellow);
    }}

    .feature-card-title {{
        font-size: 1.05rem;
        font-weight: 700;
        color: var(--color-text-primary) !important;
        margin: 0 0 8px 0;
    }}

    .feature-card-desc {{
        font-size: 0.9rem;
        line-height: 1.6;
        color: var(--color-text-muted) !important;
        margin: 0;
    }}

    /* ─── Footer ─── */
    .site-footer {{
        border-top: 1px solid var(--color-border);
        padding: 32px 0 40px 0;
        text-align: center;
    }}

    .footer-inner {{
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 6px;
    }}

    .footer-copyright {{
        font-size: 0.875rem;
        font-weight: 600;
        color: var(--color-text-secondary) !important;
        margin: 0;
    }}

    .footer-tagline {{
        font-size: 0.82rem;
        color: var(--color-text-muted) !important;
        margin: 0;
    }}

    /* ─── Responsive Breakpoints ─── */
    @media (max-width: 1024px) {{
        .features-grid {{
            grid-template-columns: repeat(2, 1fr);
        }}
    }}

    @media (max-width: 768px) {{
        .nav-hamburger {{
            display: inline-flex;
        }}

        .nav-actions {{
            display: none;
            width: 100%;
            flex-direction: column;
            align-items: stretch;
            padding: 12px 0 16px 0;
            border-top: 1px solid var(--color-border);
            gap: 10px;
        }}

        .nav-checkbox:checked ~ .nav-actions {{
            display: flex;
        }}

        .hero-section {{
            padding: 52px 0 36px 0;
        }}

        .stats-grid {{
            grid-template-columns: repeat(2, 1fr);
            gap: 16px 0;
        }}

        .stat-cell:nth-child(2n) {{
            border-right: none;
        }}

        /* Keep compact navbar (Login page) on a single row on mobile */
        .site-header-compact .nav-actions {{
            display: flex !important;
            width: auto !important;
            flex-direction: row !important;
            border-top: none !important;
            padding: 0 !important;
            gap: 8px !important;
        }}

        .site-header-compact .btn-theme-toggle,
        .site-header-compact .btn-secondary-nav {{
            padding: 0 12px !important;
            height: 34px !important;
            font-size: 0.82rem !important;
        }}
    }}

    @media (max-width: 640px) {{
        .features-grid {{
            grid-template-columns: 1fr;
        }}

        .hero-actions {{
            width: 100%;
            flex-direction: column;
        }}

        .btn-primary-hero,
        .btn-secondary-hero {{
            width: 100%;
            box-sizing: border-box;
        }}
    }}

    /* ─── Streamlit Native Buttons & Inputs (Login + Dashboard Contrast Fix) ─── */
    .stButton > button,
    div[data-testid="stFormSubmitButton"] > button {{
        border-radius: var(--radius-md) !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        height: 40px !important;
        font-family: var(--font-sans) !important;
        transition: all 0.2s ease !important;
    }}

    .stButton > button:not([kind="primary"]) {{
        background-color: var(--color-surface) !important;
        color: var(--color-text-primary) !important;
        border: 1.5px solid var(--color-border-subtle) !important;
    }}

    .stButton > button:not([kind="primary"]) p,
    .stButton > button:not([kind="primary"]) span {{
        color: var(--color-text-primary) !important;
    }}

    button[kind="primary"],
    .stButton > button[kind="primary"],
    div[data-testid="stFormSubmitButton"] > button[kind="primary"] {{
        background: var(--color-primary) !important;
        color: var(--color-primary-contrast) !important;
        font-weight: 700 !important;
        border: none !important;
        box-shadow: var(--shadow-btn-primary) !important;
    }}

    button[kind="primary"] p,
    button[kind="primary"] span,
    .stButton > button[kind="primary"] p,
    .stButton > button[kind="primary"] span,
    div[data-testid="stFormSubmitButton"] > button p,
    div[data-testid="stFormSubmitButton"] > button span {{
        color: var(--color-primary-contrast) !important;
        font-weight: 700 !important;
    }}

    button[kind="primary"]:hover,
    .stButton > button[kind="primary"]:hover,
    div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {{
        background: var(--color-primary-hover) !important;
        box-shadow: var(--shadow-btn-hover) !important;
    }}

    /* ─── Dashboard & CRM Styles (Token-Powered) ─── */
    [data-testid="stSidebar"] {{
        background: var(--color-sidebar-bg) !important;
        border-right: 1px solid var(--color-border) !important;
    }}
    [data-testid="stSidebar"] hr {{
        border-color: var(--color-border) !important;
    }}

    .brand-logo-container {{
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 10px 4px 20px 4px;
        border-bottom: 1px solid var(--color-border);
        margin-bottom: 18px;
    }}
    .brand-logo-icon {{
        width: 38px;
        height: 38px;
        background: var(--color-primary);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 1.05rem;
        color: var(--color-primary-contrast);
        box-shadow: var(--shadow-btn-primary);
        flex-shrink: 0;
    }}
    .brand-logo-title {{
        font-size: 1.3rem;
        font-weight: 700;
        color: #F3F7F4 !important;
    }}
    .brand-logo-title span {{ color: var(--color-primary) !important; }}

    .page-header {{
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        margin-bottom: 24px;
        padding-bottom: 18px;
        border-bottom: 1px solid var(--color-border);
    }}
    .page-header-title {{
        font-size: 1.7rem;
        font-weight: 800;
        color: var(--color-text-primary);
        margin-bottom: 4px;
    }}
    .page-header-sub {{
        font-size: 0.92rem;
        color: var(--color-text-muted);
    }}

    .kpi-card {{
        background: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-lg);
        padding: 20px 22px 18px 22px;
        position: relative;
        overflow: hidden;
        box-shadow: var(--shadow-card);
        margin-bottom: 16px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }}
    .kpi-card::before {{
        content: '';
        position: absolute;
        top: 0; left: 0;
        width: 4px;
        height: 100%;
        background: var(--color-primary);
    }}
    .kpi-card:hover {{
        transform: translateY(-3px);
        border-color: var(--color-border-hover);
    }}
    .kpi-header {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 10px;
    }}
    .kpi-title {{
        font-size: 0.78rem;
        font-weight: 700;
        color: var(--color-text-muted);
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }}
    .kpi-trend-up {{
        background: var(--color-accent-green-bg);
        color: var(--color-accent-green);
        border-radius: 9999px;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 2px 8px;
    }}
    .kpi-trend-down {{
        background: rgba(239, 68, 68, 0.14);
        color: var(--color-danger);
        border-radius: 9999px;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 2px 8px;
    }}
    .kpi-body {{
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        gap: 8px;
    }}
    .kpi-value {{
        font-size: 2.1rem;
        font-weight: 800;
        color: var(--color-text-primary);
        line-height: 1;
    }}

    .mini-chart-container {{
        display: flex;
        align-items: flex-end;
        gap: 3px;
        height: 34px;
    }}
    .mini-bar {{
        width: 5px;
        border-radius: 3px 3px 0 0;
        background: var(--color-primary);
        opacity: 0.8;
    }}

    .saas-card {{
        background: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-lg);
        padding: 22px 24px;
        box-shadow: var(--shadow-card);
        margin-bottom: 16px;
    }}
    .card-title {{
        font-size: 1rem;
        font-weight: 700;
        color: var(--color-text-primary);
        margin-bottom: 2px;
    }}
    .card-sub {{
        font-size: 0.82rem;
        color: var(--color-text-muted);
        margin-bottom: 14px;
    }}

    .shift-badge-active {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 14px;
        background: var(--color-primary-soft);
        border: 1px solid var(--color-primary-border);
        border-radius: 9999px;
        color: var(--color-primary);
        font-size: 0.8rem;
        font-weight: 700;
    }}
    .shift-dot {{
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--color-primary);
        display: inline-block;
    }}

    .insight-item {{
        display: flex;
        align-items: flex-start;
        gap: 12px;
        padding: 12px 14px;
        background: var(--color-surface-alt);
        border: 1px solid var(--color-border);
        border-left: 3px solid var(--color-primary);
        border-radius: var(--radius-md);
        margin-bottom: 10px;
    }}
    .insight-item.insight-yellow {{ border-left-color: var(--color-accent-yellow); }}
    .insight-item.insight-blue   {{ border-left-color: var(--color-accent-blue); }}
    .insight-dot {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-top: 5px;
        flex-shrink: 0;
    }}
    .insight-dot-green  {{ background: var(--color-primary); }}
    .insight-dot-yellow {{ background: var(--color-accent-yellow); }}
    .insight-dot-blue   {{ background: var(--color-accent-blue); }}
    .insight-text {{
        font-size: 0.87rem;
        line-height: 1.5;
        color: var(--color-text-primary);
    }}

    .schedule-item {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 12px 14px;
        background: var(--color-surface-alt);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-md);
        margin-bottom: 10px;
    }}
    .schedule-time {{
        font-weight: 700;
        font-size: 0.95rem;
        color: var(--color-text-primary);
    }}
    .schedule-label {{
        font-size: 0.78rem;
        color: var(--color-text-muted);
    }}
    .schedule-pill-active {{
        background: var(--color-primary);
        color: var(--color-primary-contrast);
        font-weight: 700;
        font-size: 0.75rem;
        padding: 4px 11px;
        border-radius: 9999px;
    }}
    .schedule-pill-pending {{
        background: var(--color-surface);
        color: var(--color-text-secondary);
        font-weight: 600;
        font-size: 0.75rem;
        padding: 4px 11px;
        border-radius: 9999px;
        border: 1px solid var(--color-border-subtle);
    }}

    .form-section-title {{
        font-size: 1.1rem;
        font-weight: 700;
        color: var(--color-text-primary);
        margin-bottom: 4px;
    }}
    .form-section-desc {{
        font-size: 0.87rem;
        color: var(--color-text-muted);
        margin-bottom: 20px;
        padding-bottom: 16px;
        border-bottom: 1px solid var(--color-border);
    }}

    .empty-state {{
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 48px 24px;
        background: var(--color-surface-alt);
        border: 1px dashed var(--color-border-subtle);
        border-radius: var(--radius-lg);
        text-align: center;
        margin: 8px 0 16px 0;
    }}
    .empty-state-icon {{
        width: 52px;
        height: 52px;
        border-radius: var(--radius-md);
        background: var(--color-primary-soft);
        border: 1px solid var(--color-primary-border);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.3rem;
        font-weight: 800;
        color: var(--color-primary);
        margin-bottom: 14px;
    }}
    .empty-state-title {{
        font-size: 1.05rem;
        font-weight: 700;
        color: var(--color-text-primary);
        margin-bottom: 6px;
    }}
    .empty-state-hint {{
        font-size: 0.87rem;
        color: var(--color-text-muted);
        max-width: 320px;
        line-height: 1.55;
    }}

    .stTabs [data-baseweb="tab-list"] {{
        gap: 6px !important;
        border-bottom: 1.5px solid var(--color-border) !important;
        background: transparent !important;
    }}
    .stTabs [data-baseweb="tab"] {{
        height: 40px !important;
        border-radius: 10px 10px 0 0 !important;
        padding: 6px 20px !important;
        font-weight: 600 !important;
        color: var(--color-text-muted) !important;
        background: transparent !important;
        border: 1px solid transparent !important;
    }}
    .stTabs [aria-selected="true"] {{
        background: var(--color-surface) !important;
        color: var(--color-primary) !important;
        border-color: var(--color-border) !important;
        font-weight: 700 !important;
    }}

    [data-testid="stTextInput"] label,
    [data-testid="stTextInput"] label p,
    [data-testid="stSelectbox"] label,
    [data-testid="stNumberInput"] label,
    [data-testid="stDateInput"] label,
    [data-testid="stTextArea"] label {{
        color: var(--color-text-muted) !important;
        font-size: 0.85rem !important;
        font-weight: 600 !important;
    }}

    [data-baseweb="input"] {{
        background-color: var(--color-input-bg) !important;
        border: 1.5px solid var(--color-border-subtle) !important;
        border-radius: 10px !important;
    }}

    [data-baseweb="input"]:focus-within {{
        border-color: var(--color-primary) !important;
        box-shadow: 0 0 0 2px var(--color-primary-soft) !important;
    }}

    input, textarea, select {{
        color: var(--color-text-primary) !important;
        background-color: var(--color-input-bg) !important;
    }}

    [data-testid="stDataFrame"] {{
        border: 1px solid var(--color-border) !important;
        border-radius: 14px !important;
        overflow: hidden !important;
    }}
    [data-testid="stMetric"] {{
        background: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-md);
        padding: 16px 18px;
    }}

    /* ─── Admin Dashboard Header, KPI Grid, Schedule, Insights & Activity Table ─── */
    .sr-only {{
        position: absolute;
        width: 1px;
        height: 1px;
        padding: 0;
        margin: -1px;
        overflow: hidden;
        clip: rect(0, 0, 0, 0);
        border: 0;
    }}

    .dash-top-header {{
        padding: 4px 0;
    }}
    .dash-greeting-text {{
        font-size: 1.15rem;
        font-weight: 700;
        color: var(--color-text-primary);
        line-height: 1.25;
    }}
    .dash-date-text {{
        font-size: 0.85rem;
        color: var(--color-text-muted);
        margin-top: 2px;
    }}
    .shift-pill-wrap {{
        display: flex;
        align-items: center;
        justify-content: center;
        padding-top: 6px;
    }}
    .dash-toggle-wrap {{
        display: flex;
        justify-content: flex-end;
    }}
    .dash-toggle-wrap .btn-theme-toggle {{
        width: 100%;
        height: 40px;
    }}
    .last-updated-text {{
        text-align: right;
        font-size: 0.75rem;
        color: var(--color-text-muted);
        margin-top: 4px;
    }}

    /* KPI 4-Column Responsive Grid */
    .kpi-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 16px;
        margin-bottom: 20px;
    }}
    .kpi-grid .kpi-card {{
        margin-bottom: 0;
    }}
    .kpi-unit {{
        font-size: 1.1rem;
        color: var(--color-primary);
        font-weight: 700;
    }}

    /* Shift Schedule */
    .card-header-row {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
        margin-bottom: 2px;
    }}
    .card-month-tag {{
        font-size: 0.78rem;
        font-weight: 700;
        color: var(--color-primary);
    }}
    .schedule-pill-done {{
        background: var(--color-accent-green-bg);
        color: var(--color-accent-green);
        font-weight: 700;
        font-size: 0.75rem;
        padding: 4px 11px;
        border-radius: 9999px;
    }}

    /* Smart Insights Severities */
    .insight-info    {{ border-left-color: var(--color-accent-blue); }}
    .insight-warning {{ border-left-color: var(--color-accent-yellow); }}
    .insight-success {{ border-left-color: var(--color-primary); }}
    .insight-dot-info    {{ background: var(--color-accent-blue); }}
    .insight-dot-warning {{ background: var(--color-accent-yellow); }}
    .insight-dot-success {{ background: var(--color-primary); }}
    .insights-empty,
    .recent-empty {{
        padding: 20px;
        text-align: center;
        color: var(--color-text-muted);
        font-size: 0.9rem;
        background: var(--color-surface-alt);
        border: 1px dashed var(--color-border-subtle);
        border-radius: var(--radius-md);
    }}

    /* Recent Activity Table */
    .recent-activity-section {{
        margin-top: 12px;
    }}
    .recent-header {{
        margin-bottom: 12px;
    }}
    .recent-title {{
        font-size: 1.2rem;
        font-weight: 700;
        color: var(--color-text-primary) !important;
        margin: 0 0 2px 0;
    }}
    .recent-sub {{
        font-size: 0.85rem;
        color: var(--color-text-muted) !important;
        margin: 0;
    }}
    .activity-table-wrap {{
        width: 100%;
        overflow-x: auto;
        border: 1px solid var(--color-border);
        border-radius: var(--radius-lg);
        background: var(--color-surface);
        box-shadow: var(--shadow-card);
        max-height: 420px;
    }}
    .activity-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 0.875rem;
        min-width: 720px;
    }}
    .activity-table thead th {{
        position: sticky;
        top: 0;
        z-index: 2;
        background: var(--color-surface-alt);
        color: var(--color-text-muted);
        font-weight: 700;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        text-align: left;
        padding: 12px 14px;
        border-bottom: 1px solid var(--color-border);
        white-space: nowrap;
    }}
    .activity-table tbody td {{
        padding: 11px 14px;
        color: var(--color-text-primary);
        border-bottom: 1px solid var(--color-border);
        white-space: nowrap;
    }}
    .activity-table tbody tr:nth-child(even) {{
        background: var(--color-surface-alt);
    }}
    .activity-table tbody tr:last-child td {{
        border-bottom: none;
    }}
    .activity-table .num-col {{
        text-align: right !important;
        font-variant-numeric: tabular-nums;
    }}

    /* Inline Error Card */
    .error-panel-card {{
        background: var(--color-danger-bg);
        border: 1px solid var(--color-danger-border);
        color: var(--color-danger);
        border-radius: var(--radius-md);
        padding: 14px 16px;
        font-size: 0.88rem;
        font-weight: 600;
        margin-bottom: 12px;
    }}

    @media (max-width: 1024px) {{
        .kpi-grid {{
            grid-template-columns: repeat(2, 1fr);
        }}
    }}
    @media (max-width: 480px) {{
        .kpi-grid {{
            grid-template-columns: 1fr;
        }}
    }}

    /* ─── Shared DataTable Component ─── */
    .dt-container {{
        width: 100%;
        overflow-x: auto;
        border: 1px solid var(--color-border);
        border-radius: var(--radius-xl);
        background: var(--color-surface);
        box-shadow: var(--shadow-card);
        max-height: 460px;
        transition: border-color var(--dur-normal) var(--ease-enter),
                    background-color var(--dur-normal) var(--ease-enter);
    }}

    .dt-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 15px;
        min-width: 680px;
    }}

    @media (min-width: 1024px) {{
        .dt-table {{
            font-size: 16px;
        }}
    }}

    .dt-table thead th {{
        position: sticky;
        top: 0;
        z-index: 2;
        background: var(--color-table-header-bg);
        color: var(--color-table-header-text);
        font-size: 13px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        padding: 12px 16px;
        border-bottom: 1px solid var(--color-border);
        white-space: nowrap;
        text-align: left;
    }}

    .dt-table thead th.align-right,
    .dt-table tbody td.align-right {{
        text-align: right;
        font-variant-numeric: tabular-nums;
    }}

    .dt-table thead th.align-center,
    .dt-table tbody td.align-center {{
        text-align: center;
    }}

    .dt-sort-btn {{
        color: var(--color-table-header-text) !important;
        text-decoration: none !important;
        display: inline-flex;
        align-items: center;
        gap: 4px;
        border-radius: 6px;
        padding: 2px 4px;
        margin: -2px -4px;
        transition: color var(--dur-fast) var(--ease-enter);
    }}

    .dt-sort-btn:hover {{
        color: var(--color-primary) !important;
    }}

    .dt-sort-arrow {{
        color: var(--color-primary);
        font-weight: 700;
    }}

    .dt-table tbody tr {{
        min-height: 52px;
        transition: background-color var(--dur-fast) var(--ease-enter);
    }}

    .dt-table tbody td {{
        padding: 12px 16px;
        height: 52px;
        box-sizing: border-box;
        color: var(--color-text-primary);
        border-bottom: 1px solid var(--color-border);
        white-space: nowrap;
    }}

    .dt-table tbody tr:nth-child(even) {{
        background: var(--color-zebra-tint);
    }}

    .dt-table tbody tr:hover {{
        background: var(--color-row-hover);
    }}

    .dt-table tbody tr:last-child td {{
        border-bottom: none;
    }}

    /* ─── Shared Tabs Component ─── */
    .shared-tabs-track {{
        position: relative;
        width: 100%;
        height: 2px;
        background: var(--color-border);
        border-radius: 2px;
        margin: 4px 0 20px 0;
        overflow: hidden;
    }}

    .shared-tabs-indicator {{
        height: 2px;
        background: var(--color-primary);
        border-radius: 2px;
        transition: transform var(--dur-normal) var(--ease-enter);
    }}

    button[data-testid^="baseButton"] {{
        min-height: 44px !important;
    }}

    /* ─── Shared Skeleton Loader (60fps transform shimmer + reserved height) ─── */
    .skeleton-table {{
        display: flex;
        flex-direction: column;
        gap: 10px;
        padding: 16px;
        border-radius: var(--radius-xl);
        border: 1px solid var(--color-border);
        background: var(--color-surface);
        min-height: 280px;
    }}

    .skeleton-row {{
        height: 44px;
        border-radius: 8px;
        background: var(--color-skeleton-base);
        position: relative;
        overflow: hidden;
    }}

    .skeleton-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 16px;
        min-height: 118px;
    }}

    .skeleton-card {{
        height: 118px;
        border-radius: var(--radius-lg);
        background: var(--color-skeleton-base);
        position: relative;
        overflow: hidden;
    }}

    .skeleton-row::after,
    .skeleton-card::after {{
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(90deg, transparent, var(--color-skeleton-shine), transparent);
        transform: translateX(-100%);
        animation: shimmerSlide 1.2s infinite var(--ease-enter);
    }}

    /* ─── 60fps Motion System (transform + opacity only) ─── */
    @keyframes fadeSlideUp {{
        from {{ opacity: 0; transform: translateY(8px); }}
        to   {{ opacity: 1; transform: translateY(0); }}
    }}

    @keyframes fadeInOnly {{
        from {{ opacity: 0; }}
        to   {{ opacity: 1; }}
    }}

    @keyframes barGrow {{
        from {{ opacity: 0; transform: scaleY(0.15); }}
        to   {{ opacity: 0.85; transform: scaleY(1); }}
    }}

    @keyframes shimmerSlide {{
        from {{ transform: translateX(-100%); }}
        to   {{ transform: translateX(100%); }}
    }}

    /* Smooth theme color transitions (250ms, no flash) */
    .stApp, .kpi-card, .saas-card, .feature-card, .site-header, .dt-container {{
        transition: background-color var(--dur-normal) var(--ease-enter),
                    color var(--dur-normal) var(--ease-enter),
                    border-color var(--dur-normal) var(--ease-enter),
                    transform var(--dur-fast) var(--ease-enter),
                    box-shadow var(--dur-fast) var(--ease-enter);
    }}

    /* Page transition: fade + 8px slide-up */
    .page-enter {{
        animation: fadeSlideUp var(--dur-slow) var(--ease-enter) both;
    }}

    /* First load: 40ms stagger on cards and KPI tiles */
    .stagger-item {{
        animation: fadeSlideUp var(--dur-slow) var(--ease-enter) both;
        animation-delay: calc(var(--stagger-i, 0) * 40ms);
    }}

    /* Table rows: subtle stagger fade-in */
    .dt-row {{
        animation: fadeInOnly var(--dur-normal) var(--ease-enter) both;
        animation-delay: calc(var(--stagger-i, 0) * 20ms);
    }}

    /* Chart bars animate in over 400ms from bottom */
    .mini-bar {{
        transform-origin: bottom;
        animation: barGrow var(--dur-chart) var(--ease-enter) both;
        animation-delay: calc(var(--stagger-i, 0) * 30ms);
    }}

    /* Hover lift (2px) & button press scale (0.98) */
    .kpi-card:hover,
    .feature-card:hover,
    .saas-card:hover {{
        transform: translateY(-2px);
    }}

    button:active,
    .btn-primary-nav:active,
    .btn-primary-hero:active,
    .btn-secondary-hero:active,
    .btn-theme-toggle:active {{
        transform: scale(0.98) !important;
    }}

    /* Reduced Motion & Testing Override */
    @media (prefers-reduced-motion: reduce) {{
        .page-enter, .stagger-item, .dt-row {{
            animation: fadeInOnly var(--dur-fast) ease both !important;
            animation-delay: 0ms !important;
        }}
        .mini-bar {{
            animation: none !important;
        }}
        .kpi-card:hover, .feature-card:hover, .saas-card:hover,
        button:active, .btn-primary-nav:active, .btn-primary-hero:active {{
            transform: none !important;
        }}
        .shared-tabs-indicator {{
            transition: none !important;
        }}
        .skeleton-row::after, .skeleton-card::after {{
            animation: none !important;
        }}
    }}

    {"/* DISABLE_MOTION=True override */ .page-enter, .stagger-item, .dt-row, .mini-bar, .skeleton-row::after, .skeleton-card::after { animation: none !important; } .kpi-card:hover, .feature-card:hover, .saas-card:hover, button:active { transform: none !important; }" if disable_motion else ""}
</style>
"""


def render_mini_sparkline(heights=(15, 24, 18, 32, 22, 38, 28, 42)):
    """Render an HTML/CSS mini sparkline bar chart inside KPI cards."""
    bars = "".join(
        f'<div class="mini-bar" style="height: {h}px;"></div>' for h in heights
    )
    return f'<div class="mini-chart-container">{bars}</div>'


def render_page_header(title: str, subtitle: str, right_html: str = "") -> str:
    """Render a consistent page section header with optional right-side element."""
    return f"""
    <div class="page-header">
        <div class="page-header-left">
            <div class="page-header-title">{title}</div>
            <div class="page-header-sub">{subtitle}</div>
        </div>
        {f'<div style="flex-shrink:0; display:flex; align-items:center;">{right_html}</div>' if right_html else ''}
    </div>
    """


def render_empty_state(icon_char: str, title: str, hint: str) -> str:
    """Render a styled empty state card."""
    return f"""
    <div class="empty-state">
        <div class="empty-state-icon">{icon_char}</div>
        <div class="empty-state-title">{title}</div>
        <div class="empty-state-hint">{hint}</div>
    </div>
    """
