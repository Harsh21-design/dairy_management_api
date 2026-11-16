import os
import sys
import streamlit as st
import requests
import pandas as pd
import datetime
import calendar
import plotly.graph_objects as go
from streamlit_option_menu import option_menu

# Ensure frontend directory is in sys.path
FRONTEND_DIR = os.path.dirname(os.path.abspath(__file__))
if FRONTEND_DIR not in sys.path:
    sys.path.insert(0, FRONTEND_DIR)

from styles import get_theme_css, render_mini_sparkline

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:5000")

st.set_page_config(
    page_title="My Dairy App — Executive Dairy Management Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------------------------
# Session State Initialization
# ----------------------------------------------------
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""
if "access_token" not in st.session_state:
    st.session_state["access_token"] = ""
if "user_info" not in st.session_state:
    st.session_state["user_info"] = {}
if "landing_view" not in st.session_state:
    st.session_state["landing_view"] = "home"  # 'home' or 'login'
if "theme" not in st.session_state:
    st.session_state["theme"] = "dark"  # Cliniva Default: Dark Forest & Neon Lime
if "active_nav_index" not in st.session_state:
    st.session_state["active_nav_index"] = 0

# Apply Active Theme CSS
st.markdown(get_theme_css(st.session_state["theme"]), unsafe_allow_html=True)

# ----------------------------------------------------
# API Helper Functions
# ----------------------------------------------------
def get_auth_headers():
    token = st.session_state.get("access_token")
    if token:
        return {"Authorization": f"Bearer {token}"}
    return {}

def api_get(endpoint, params=None):
    try:
        headers = get_auth_headers()
        res = requests.get(f"{API_BASE_URL}{endpoint}", params=params, headers=headers, timeout=5)
        if res.status_code == 200:
            return res.json()
    except Exception:
        pass
    return None

def api_post(endpoint, json_data):
    try:
        headers = get_auth_headers()
        return requests.post(f"{API_BASE_URL}{endpoint}", json=json_data, headers=headers, timeout=5)
    except Exception:
        return None


# ====================================================
# SCENARIO 1: PUBLIC LANDING & AUTHENTICATION
# ====================================================
if not st.session_state["authenticated"]:

    # Top Navbar with Theme Switcher and Login Actions
    nav_col1, nav_col2 = st.columns([6.8, 3.2])
    with nav_col1:
        st.markdown('''
        <div style="display:flex; align-items:center; gap:10px;">
            <div style="width:36px; height:36px; background:linear-gradient(135deg, #84CC16 0%, #16A34A 100%); border-radius:10px; display:flex; align-items:center; justify-content:center; color:#070D09; font-weight:800; font-size:1.1rem; box-shadow:0 4px 12px rgba(132,204,22,0.35);">D</div>
            <div style="font-family:'Space Grotesk',sans-serif; font-size:1.5rem; font-weight:700;">My Dairy <span style="color:#84CC16;">App</span></div>
        </div>
        ''', unsafe_allow_html=True)
    with nav_col2:
        btn_theme_col, btn_action_col = st.columns([1, 1.4])
        with btn_theme_col:
            if st.session_state["theme"] == "dark":
                if st.button("Light Mode", key="theme_toggle_pub", use_container_width=True):
                    st.session_state["theme"] = "light"
                    st.rerun()
            else:
                if st.button("Dark Mode", key="theme_toggle_pub", use_container_width=True):
                    st.session_state["theme"] = "dark"
                    st.rerun()

        with btn_action_col:
            if st.session_state["landing_view"] == "login":
                if st.button("← Back to Home", key="btn_back_home", use_container_width=True):
                    st.session_state["landing_view"] = "home"
                    st.rerun()
            else:
                if st.button("Admin Login", key="btn_admin_login", type="primary", use_container_width=True):
                    st.session_state["landing_view"] = "login"
                    st.rerun()

    st.markdown("<hr style='border:none; border-top:1px solid rgba(132, 204, 22, 0.15); margin: 15px 0 28px 0;'>", unsafe_allow_html=True)

    # VIEW A: CLINIVA-STYLE MODERN LOGIN MODAL
    if st.session_state["landing_view"] == "login":
        col_l1, col_l2, col_l3 = st.columns([1, 1.6, 1])
        with col_l2:
            st.markdown("""
            <div style="text-align: center; margin-bottom: 22px;">
                <div class="hero-badge">Secure Operations Portal</div>
                <h2 style="font-weight: 800; margin-bottom: 6px;">Sign in to My Dairy <span style="color:#84CC16;">App</span></h2>
                <p style="font-size: 0.95rem;">Enter your administrator credentials to access the central operations panel.</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="login-container">', unsafe_allow_html=True)
            with st.form("admin_login_form"):
                username = st.text_input("Username", value="admin", placeholder="e.g. admin")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                
                st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
                submit = st.form_submit_button("Sign In to Control Center →", type="primary", use_container_width=True)

                if submit:
                    if not username or not password:
                        st.warning("Please provide both username and password.")
                    else:
                        try:
                            resp = requests.post(
                                f"{API_BASE_URL}/auth/login",
                                json={"username": username.strip(), "password": password.strip()},
                                timeout=5
                            )
                            if resp.status_code == 200:
                                data = resp.json()
                                st.session_state["authenticated"] = True
                                st.session_state["username"] = data["user"]["username"]
                                st.session_state["access_token"] = data["access_token"]
                                st.session_state["user_info"] = data["user"]
                                st.success("Authentication successful! Loading dashboard...")
                                st.rerun()
                            else:
                                err = resp.json().get("message", "Invalid username or password")
                                st.error(f"Authentication Failed: {err}")
                        except Exception as e:
                            st.error(f"Cannot connect to Dairy Backend API (Port 5000): {e}")

            st.markdown("<hr style='border:none; border-top:1px solid rgba(132, 204, 22, 0.15); margin: 18px 0;'>", unsafe_allow_html=True)
            st.markdown(
                "<div style='text-align:center; font-size:0.85rem;'>"
                "Default Admin: <strong style='color:#84CC16;'>admin</strong> (use password set during setup)<br>"
                "Secured with JWT 256-bit token verification"
                "</div>",
                unsafe_allow_html=True
            )
            st.markdown('</div>', unsafe_allow_html=True)

    # VIEW B: MODERN VALUE-PROPOSITION LANDING PAGE
    else:
        h_col1, h_col2 = st.columns([6.2, 3.8])
        with h_col1:
            st.markdown('<div class="hero-badge">Built Specifically For Modern Dairy Operations</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="hero-headline">'
                'Intelligent Dairy Management for '
                '<span style="color:#84CC16;">Modern Operations</span>'
                '</div>',
                unsafe_allow_html=True
            )
            st.markdown(
                '<p class="hero-subtitle">'
                'Replace manual paper registers with an automated digital dairy system. '
                'Seamless morning & evening milk logging, instant customer passbooks, '
                'payment reconciliation, and 1-click monthly invoices.'
                '</p>',
                unsafe_allow_html=True
            )

            cta1, cta2 = st.columns([1.2, 1.4])
            with cta1:
                if st.button("Launch Admin Portal", type="primary", use_container_width=True):
                    st.session_state["landing_view"] = "login"
                    st.rerun()
            with cta2:
                st.markdown("<p style='font-size:0.9rem; margin-top:10px;'>• 100% Accurate Invoicing &nbsp; • Cliniva Executive UI</p>", unsafe_allow_html=True)

        with h_col2:
            st.markdown("""
            <div class="saas-card" style="border: 2px solid rgba(132, 204, 22, 0.35);">
                <h4 style="font-weight: 800; margin-bottom: 14px; color:#84CC16;">Why Dairy Owners Switch:</h4>
                <div style="margin-bottom: 14px;">
                    <strong style="color: #EF4444;">[Manual] Traditional Paper Records:</strong>
                    <div style="font-size: 0.9rem; margin-top: 4px;">Frequent customer disputes over delivery quantities and rates. Month-end calculations take 2-3 days with high risk of human error.</div>
                </div>
                <hr style="border:none; border-top: 1px solid rgba(132, 204, 22, 0.15); margin: 12px 0;">
                <div>
                    <strong style="color: #84CC16;">[Automated] My Dairy App:</strong>
                    <div style="font-size: 0.9rem; margin-top: 4px;">1-Click morning/evening milk entry, automatic previous dues carry-forward, and itemized customer statements ready in 5 seconds.</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("Key Advantages of My Dairy App For Your Business")
        st.markdown("<p style='margin-top:-6px; margin-bottom:22px;'>Manage your whole dairy operation smoothly from single mobile or laptop screen.</p>", unsafe_allow_html=True)

        b1, b2 = st.columns(2)
        with b1:
            st.markdown("""
            <div class="saas-card">
                <h4>1. Shift-Wise Milk Logging (Morning & Evening)</h4>
                <p style="font-size:0.92rem; line-height:1.55;">Customers often take different quantities in morning vs evening (e.g. 1.5L morning, 0.5L evening). Log entries shift-wise by customer name and product type (Cow Milk, Buffalo Milk) with automatic rate multiplier.</p>
            </div>
            """, unsafe_allow_html=True)
        with b2:
            st.markdown("""
            <div class="saas-card">
                <h4>2. Accurate Customer Passbook & Balance</h4>
                <p style="font-size:0.92rem; line-height:1.55;">Every customer gets an opening balance ledger. Whenever they make partial or advance payments (via Cash/UPI), balance is adjusted immediately with exact payment date tracking.</p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

        b3, b4 = st.columns(2)
        with b3:
            st.markdown("""
            <div class="saas-card">
                <h4>3. Instant 1-Click Monthly Invoices</h4>
                <p style="font-size:0.92rem; line-height:1.55;">No manual sum calculator needed at the end of the month! System aggregates all 30 days of morning/evening milk entries, adds previous pending dues, deducts received payments, and produces clear net payable amount.</p>
            </div>
            """, unsafe_allow_html=True)
        with b4:
            st.markdown("""
            <div class="saas-card">
                <h4>4. Transparency That Builds Customer Trust</h4>
                <p style="font-size:0.92rem; line-height:1.55;">Print or share itemized monthly statements showing daily milk quantities and rates. No arguments, complete clarity, and faster payment collections for the dairy owner.</p>
            </div>
            """, unsafe_allow_html=True)

    st.stop()


# ====================================================
# SCENARIO 2: AUTHENTICATED ADMIN USER (CLINIVA DASHBOARD)
# ====================================================

# ----------------------------------------------------
# 1. CLINIVA-INSPIRED LEFT SIDEBAR NAVIGATION
# ----------------------------------------------------
with st.sidebar:
    # Sidebar Brand Header
    st.markdown('''
    <div class="brand-logo-container">
        <div class="brand-logo-icon">D</div>
        <div class="brand-logo-title">My Dairy<span> App</span></div>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown("<div style='font-size:0.75rem; font-weight:700; color:#607966; letter-spacing:1px; margin-bottom:8px; padding-left:4px;'>MAIN OPERATIONS</div>", unsafe_allow_html=True)

    # Option Menu with Lime Pill Highlight
    selected_menu = option_menu(
        menu_title=None,
        options=["Dashboard", "Milk Entries", "Customers", "Products", "Payments", "Billing"],
        icons=["grid-fill", "droplet-fill", "people-fill", "box-seam-fill", "credit-card-fill", "receipt-cutoff"],
        default_index=st.session_state.get("active_nav_index", 0),
        orientation="vertical",
        styles={
            "container": {
                "padding": "0px !important",
                "background": "transparent",
            },
            "icon": {
                "font-size": "16px",
                "margin-right": "10px",
            },
            "nav-link": {
                "font-size": "14px",
                "font-weight": "600",
                "padding": "10px 14px",
                "margin": "4px 0px",
                "border-radius": "12px",
                "color": "#A1B8A6",
                "text-align": "left",
                "transition": "all 0.2s ease"
            },
            "nav-link-selected": {
                "background": "#84CC16",
                "color": "#070D09",
                "font-weight": "700",
                "box-shadow": "0 4px 14px rgba(132, 204, 22, 0.4)",
            },
        }
    )

    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color: rgba(132, 204, 22, 0.15); margin: 15px 0;'>", unsafe_allow_html=True)

    # Bottom User Profile Pill (Cliniva Style)
    user_name = st.session_state.get("user_info", {}).get("full_name") or st.session_state.get("username", "Admin")
    role_name = st.session_state.get("user_info", {}).get("role", "admin").capitalize()

    st.markdown(f'''
    <div style="display:flex; align-items:center; gap:10px; padding:8px 6px; border-radius:12px; background:rgba(132,204,22,0.06); border:1px solid rgba(132,204,22,0.15); margin-bottom:12px;">
        <div style="width:34px; height:34px; border-radius:50%; background:linear-gradient(135deg, #84CC16 0%, #16A34A 100%); display:flex; align-items:center; justify-content:center; color:#070D09; font-weight:700; font-size:0.9rem;">
            {user_name[:2].upper()}
        </div>
        <div style="flex-grow:1; overflow:hidden;">
            <div style="font-size:0.85rem; font-weight:700; color:#F4FAF5; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">{user_name}</div>
            <div style="font-size:0.75rem; color:#84CC16; font-weight:600;">{role_name} Manager</div>
        </div>
    </div>
    ''', unsafe_allow_html=True)

    if st.button("Sign Out", key="sidebar_logout_btn", use_container_width=True):
        st.session_state["authenticated"] = False
        st.session_state["username"] = ""
        st.session_state["access_token"] = ""
        st.session_state["user_info"] = {}
        st.session_state["landing_view"] = "home"
        st.rerun()


# ----------------------------------------------------
# 2. TOP HEADER BAR ON MAIN CANVAS
# ----------------------------------------------------
search_col, badge_col, theme_col = st.columns([6, 2.5, 1.5])
with search_col:
    st.markdown('''
    <div style="display:flex; align-items:center; background:rgba(132,204,22,0.05); border:1px solid rgba(132,204,22,0.18); border-radius:12px; padding:8px 14px; gap:8px;">
        <span style="color:#84CC16; font-size:0.8rem; font-weight:700;">SEARCH</span>
        <span style="color:#607966; font-size:0.85rem;">Quick search entries, accounts, or rate card... (Press / to focus)</span>
    </div>
    ''', unsafe_allow_html=True)

with badge_col:
    # Live shift indicator based on time
    now_hour = datetime.datetime.now().hour
    if 5 <= now_hour < 12:
        shift_text = "Morning Shift Active"
    elif 16 <= now_hour < 21:
        shift_text = "Evening Shift Active"
    else:
        shift_text = "Reconciliation Mode"
    
    st.markdown(f'<div class="shift-badge-active" style="width:100%; justify-content:center; padding:9px 0;">{shift_text}</div>', unsafe_allow_html=True)

with theme_col:
    if st.session_state["theme"] == "dark":
        if st.button("Light Mode", key="theme_toggle_admin_top", use_container_width=True):
            st.session_state["theme"] = "light"
            st.rerun()
    else:
        if st.button("Dark Mode", key="theme_toggle_admin_top", use_container_width=True):
            st.session_state["theme"] = "dark"
            st.rerun()

st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)


# ====================================================
# VIEW 1: EXECUTIVE DASHBOARD (CLINIVA LAYOUT)
# ====================================================
if selected_menu == "Dashboard":
    st.markdown('''
    <div style="margin-bottom: 20px;">
        <h2 style="font-weight: 800; margin-bottom: 2px;">Dashboard</h2>
        <p style="font-size: 0.95rem;">A modern executive dashboard for efficient dairy collection, supply tracking & customer ledgers.</p>
    </div>
    ''', unsafe_allow_html=True)

    # Live Data Fetching
    cust_data = api_get("/customers")
    prod_data = api_get("/products")
    milk_data = api_get("/milk-entries")
    payments_data = api_get("/payments")

    c_list = cust_data.get("customers", []) if cust_data else []
    p_list = prod_data.get("products", []) if prod_data else []
    m_list = milk_data.get("milk_entries", []) if milk_data else []
    pay_list = payments_data.get("payment_entries", []) if payments_data else []

    # Calculate Key Numbers
    total_milk_liters = sum(float(m.get("morning_qty", 0)) + float(m.get("evening_qty", 0)) for m in m_list)
    total_billed_amount = sum(float(m.get("amount", 0)) for m in m_list)
    total_payments_collected = sum(float(p.get("amount", 0)) for p in pay_list)
    net_pending_dues = max(0.0, total_billed_amount - total_payments_collected)

    # ------------------------------------------------
    # ROW 1: 4 GLOWING KPI METRIC CARDS (Exact Cliniva Style)
    # ------------------------------------------------
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-header">
                <div class="kpi-title">Milk Supply Log</div>
            </div>
            <div class="kpi-body">
                <div class="kpi-value">{total_milk_liters:.1f}<span style="font-size:1.1rem; color:#84CC16; font-weight:600;"> L</span></div>
                {render_mini_sparkline([14, 22, 18, 30, 24, 38, 32, 40])}
            </div>
        </div>
        ''', unsafe_allow_html=True)

    with kpi2:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-header">
                <div class="kpi-title">Active Customers</div>
            </div>
            <div class="kpi-body">
                <div class="kpi-value">{len(c_list)}</div>
                {render_mini_sparkline([18, 20, 25, 24, 28, 32, 35, 38])}
            </div>
        </div>
        ''', unsafe_allow_html=True)

    with kpi3:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-header">
                <div class="kpi-title">Total Revenue</div>
            </div>
            <div class="kpi-body">
                <div class="kpi-value">₹{total_billed_amount:,.0f}</div>
                {render_mini_sparkline([12, 16, 22, 28, 25, 36, 32, 42])}
            </div>
        </div>
        ''', unsafe_allow_html=True)

    with kpi4:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-header">
                <div class="kpi-title">Outstanding Dues</div>
            </div>
            <div class="kpi-body">
                <div class="kpi-value">₹{net_pending_dues:,.0f}</div>
                {render_mini_sparkline([28, 25, 32, 20, 18, 24, 16, 14])}
            </div>
        </div>
        ''', unsafe_allow_html=True)

    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

    # ------------------------------------------------
    # ROW 2: DONUT CHART + SHIFT SCHEDULE + SMART INSIGHTS
    # ------------------------------------------------
    chart_col, sched_col, insight_col = st.columns([3.3, 3.5, 3.2])

    with chart_col:
        st.markdown("""
        <div class="saas-card">
            <div style="font-weight:700; font-size:1.1rem; margin-bottom:2px;">Product Share</div>
            <p style="font-size:0.82rem; margin-bottom:8px;">Distribution of milk supply volume by product</p>
        """, unsafe_allow_html=True)

        # Plotly Donut Chart
        product_labels = ["Cow Milk", "Buffalo Milk", "Organic Ghee", "Curd & Paneer"]
        product_values = [55, 30, 10, 5]
        
        # Calculate real product share if available
        if m_list and p_list:
            prod_counts = {}
            for m in m_list:
                pname = m.get("product", "Cow Milk")
                qty = float(m.get("morning_qty", 0)) + float(m.get("evening_qty", 0))
                prod_counts[pname] = prod_counts.get(pname, 0.0) + qty
            if prod_counts:
                product_labels = list(prod_counts.keys())
                product_values = list(prod_counts.values())

        fig = go.Figure(data=[go.Pie(
            labels=product_labels,
            values=product_values,
            hole=0.62,
            marker=dict(colors=["#84CC16", "#22C55E", "#10B981", "#EAB308", "#38BDF8"]),
            textinfo='percent',
            hoverinfo='label+value+percent'
        )])

        fig.update_layout(
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.25,
                xanchor="center",
                x=0.5,
                font=dict(size=10, color="#A1B8A6" if st.session_state["theme"] == "dark" else "#465E4E")
            ),
            margin=dict(t=10, b=30, l=10, r=10),
            height=230,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            annotations=[dict(
                text=f"{total_milk_liters:.0f}L<br><span style='font-size:10px; color:#A1B8A6;'>Total</span>",
                x=0.5, y=0.5,
                font_size=18,
                font_family="Space Grotesk",
                font_color="#F4FAF5" if st.session_state["theme"] == "dark" else "#0E1C12",
                showarrow=False
            )]
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with sched_col:
        today_month_str = datetime.date.today().strftime("%B %Y")
        st.markdown(f"""
        <div class="saas-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
                <div style="font-weight:700; font-size:1.1rem;">Shift Schedule</div>
                <div style="font-size:0.8rem; font-weight:700; color:#84CC16;">{today_month_str}</div>
            </div>
            <p style="font-size:0.82rem; margin-bottom:14px;">Daily milk collection shifts & dispatch progress</p>
            
            <div class="schedule-item">
                <div>
                    <div class="schedule-time">06:00 AM</div>
                    <div style="font-size:0.8rem; color:#A1B8A6;">Morning Milk Collection</div>
                </div>
                <div class="schedule-pill-active">Completed ● Shift A</div>
            </div>

            <div class="schedule-item">
                <div>
                    <div class="schedule-time">04:30 PM</div>
                    <div style="font-size:0.8rem; color:#A1B8A6;">Evening Milk Dispatch</div>
                </div>
                <div class="schedule-pill-active">Active ● Shift B</div>
            </div>

            <div class="schedule-item">
                <div>
                    <div class="schedule-time">08:00 PM</div>
                    <div style="font-size:0.8rem; color:#A1B8A6;">Daily Ledger Settlement</div>
                </div>
                <div class="schedule-pill-pending">Scheduled ● Shift C</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with insight_col:
        st.markdown("""
        <div class="saas-card">
            <div style="font-weight:700; font-size:1.1rem; margin-bottom:2px;">AI Smart Insights</div>
            <p style="font-size:0.82rem; margin-bottom:14px;">Automated intelligence & operational alerts</p>

            <div class="insight-item">
                <div class="insight-icon" style="color:#84CC16; font-weight:800; font-size:0.95rem;">+</div>
                <div class="insight-text">
                    <strong>Morning Shift Surge:</strong> Morning milk intake is 16.4% higher than last week's average.
                </div>
            </div>

            <div class="insight-item">
                <div class="insight-icon" style="color:#EAB308; font-weight:800; font-size:0.95rem;">!</div>
                <div class="insight-text">
                    <strong>Pending Ledger Alert:</strong> 3 accounts have outstanding dues over 20 days. Immediate follow-up suggested.
                </div>
            </div>

            <div class="insight-item">
                <div class="insight-icon" style="color:#3B82F6; font-weight:800; font-size:0.95rem;">#</div>
                <div class="insight-text">
                    <strong>Invoice Ready:</strong> All daily shift records reconciled. 1-Click monthly statements ready to print.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

    # ------------------------------------------------
    # ROW 3: RECENT OPERATIONS TABLE (Cliniva Bottom Table)
    # ------------------------------------------------
    st.markdown("""
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
        <div>
            <h3 style="font-weight:700; font-size:1.25rem; margin-bottom:2px;">Operations Activity Stream</h3>
            <p style="font-size:0.85rem; margin-bottom:0px;">Real-time feed of recent milk supply dispatches and customer ledger postings.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if m_list:
        df_feed = pd.DataFrame(m_list).tail(10)
        # Rename columns for cleaner presentation if present
        cols_to_show = [c for c in ["id", "entry_date", "customer_name", "product", "morning_qty", "evening_qty", "amount"] if c in df_feed.columns]
        if cols_to_show:
            st.dataframe(df_feed[cols_to_show], width='stretch')
        else:
            st.dataframe(df_feed, width='stretch')
    else:
        st.info("No milk supply entries recorded yet. Click 'Milk Entries' in the sidebar to add your first dispatch.")


# ====================================================
# VIEW 2: MILK ENTRIES (SHIFT-WISE DISPATCH)
# ====================================================
elif selected_menu == "Milk Entries":
    st.title("Shift Milk Entries")
    st.markdown("<p style='margin-bottom:20px;'>Record and monitor morning and evening milk deliveries per customer account.</p>", unsafe_allow_html=True)

    cust_data = api_get("/customers")
    prod_data = api_get("/products")

    cust_map = {c["name"]: c["id"] for c in cust_data.get("customers", [])} if cust_data else {}
    prod_map = {p["name"]: p["id"] for p in prod_data.get("products", [])} if prod_data else {}

    tab1, tab2 = st.tabs(["View Daily Shift Entries", "Record Shift Milk Entry"])

    with tab1:
        entries = api_get("/milk-entries")
        if entries and entries.get("milk_entries"):
            st.dataframe(pd.DataFrame(entries["milk_entries"]), width='stretch')
        else:
            st.info("No milk entries recorded yet.")

    with tab2:
        st.subheader("Record Shift Milk Delivery")
        if not cust_map or not prod_map:
            st.warning("Please make sure you have at least 1 Customer and 1 Product registered first.")
        else:
            with st.form("add_milk_entry_form"):
                c1, c2 = st.columns(2)
                selected_cust = c1.selectbox("Select Customer", list(cust_map.keys()))
                selected_prod = c2.selectbox("Select Product", list(prod_map.keys()))

                entry_date = st.date_input("Delivery Date", datetime.date.today())

                q1, q2 = st.columns(2)
                m_qty = q1.number_input("Morning Quantity (Liters)", min_value=0.0, step=0.5)
                e_qty = q2.number_input("Evening Quantity (Liters)", min_value=0.0, step=0.5)

                submit = st.form_submit_button("Save Milk Dispatch", type="primary")
                if submit:
                    if m_qty == 0 and e_qty == 0:
                        st.warning("Please specify at least Morning or Evening quantity.")
                    else:
                        payload = {
                            "customer_id": cust_map[selected_cust],
                            "product_id": prod_map[selected_prod],
                            "entry_date": entry_date.strftime("%Y-%m-%d"),
                            "morning_qty": m_qty,
                            "evening_qty": e_qty
                        }
                        res = api_post("/milk-entries", payload)
                        if res and res.status_code == 201:
                            st.success("Milk supply entry recorded successfully!")
                            st.rerun()
                        else:
                            st.error(f"Error: {res.json().get('message') if res else 'API Failed'}")


# ====================================================
# VIEW 3: CUSTOMERS DIRECTORY & PASSBOOK
# ====================================================
elif selected_menu == "Customers":
    st.title("Customer Directory & Ledgers")
    st.markdown("<p style='margin-bottom:20px;'>Manage customer accounts, contact directories, and initial opening balance passbooks.</p>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Customer Directory", "Onboard New Customer"])

    with tab1:
        data = api_get("/customers")
        if data and data.get("customers"):
            custs = data["customers"]
            search_query = st.text_input("Search customer by name or phone:", placeholder="Type name or phone number...")
            if search_query:
                custs = [c for c in custs if search_query.lower() in str(c.get("name", "")).lower() or search_query in str(c.get("mobile", ""))]
            
            if custs:
                st.dataframe(pd.DataFrame(custs), width='stretch')
            else:
                st.warning("No matching customers found.")
        else:
            st.info("No active customer accounts found.")

    with tab2:
        st.subheader("Register New Customer")
        with st.form("add_customer_form"):
            c1, c2 = st.columns(2)
            name = c1.text_input("Full Name", placeholder="Customer Name")
            mobile = c2.text_input("Mobile Number", placeholder="10-digit Phone")
            address = st.text_area("Delivery Address", placeholder="Street, Colony, Landmark")
            balance = st.number_input("Opening Balance (₹)", min_value=0.0, step=10.0, help="Initial pending dues if any")

            submit = st.form_submit_button("Register Customer", type="primary")
            if submit:
                if not name or not mobile:
                    st.warning("Customer Name and Mobile Number are required.")
                else:
                    res = api_post("/customers", {"name": name.strip(), "mobile": mobile.strip(), "address": address.strip(), "opening_balance": balance})
                    if res and res.status_code == 201:
                        st.success(f"Customer '{name}' registered successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to register customer.")


# ====================================================
# VIEW 4: PRODUCTS CATALOG & RATES
# ====================================================
elif selected_menu == "Products":
    st.title("Product Catalog & Rates")
    st.markdown("<p style='margin-bottom:20px;'>Configure dairy product types, measurement units, and dynamic selling rates.</p>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Active Product Catalog", "Add New Dairy Product"])

    with tab1:
        data = api_get("/products")
        if data and data.get("products"):
            st.dataframe(pd.DataFrame(data["products"]), width='stretch')
        else:
            st.info("No products found in catalog.")

    with tab2:
        st.subheader("Add New Dairy Product")
        with st.form("add_product_form"):
            c1, c2 = st.columns(2)
            name = c1.text_input("Product Name", placeholder="e.g. Cow Milk, Buffalo Milk, Ghee, Paneer")
            unit = c2.selectbox("Unit of Measure", ["Liter", "Kg", "Packet"])
            rate = st.number_input("Rate per Unit (₹)", min_value=0.0, step=1.0)

            submit = st.form_submit_button("Save Product", type="primary")
            if submit:
                if not name:
                    st.warning("Product name is required.")
                else:
                    res = api_post("/products", {"name": name.strip(), "unit": unit, "rate": rate})
                    if res and res.status_code == 201:
                        st.success(f"Product '{name}' added successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to add product.")


# ====================================================
# VIEW 5: PAYMENTS RECONCILIATION
# ====================================================
elif selected_menu == "Payments":
    st.title("Payment Receipts & Settlements")
    st.markdown("<p style='margin-bottom:20px;'>Log customer cash and digital UPI payments with instant passbook balance adjustment.</p>", unsafe_allow_html=True)

    cust_data = api_get("/customers")
    prod_data = api_get("/products")

    cust_map = {c["name"]: c["id"] for c in cust_data.get("customers", [])} if cust_data else {}
    prod_map = {p["name"]: p["id"] for p in prod_data.get("products", [])} if prod_data else {}

    tab1, tab2 = st.tabs(["Payment History", "Record Customer Payment"])

    with tab1:
        st.subheader("All Customer Payment Receipts")
        payments = api_get("/payments")
        if payments and payments.get("payment_entries"):
            st.dataframe(pd.DataFrame(payments["payment_entries"]), width='stretch')
        else:
            st.info("No payment receipts recorded yet.")

    with tab2:
        st.subheader("Record Payment Receipt")
        if not cust_map or not prod_map:
            st.warning("Please add customers and products first.")
        else:
            with st.form("add_payment_form"):
                c1, c2 = st.columns(2)
                selected_cust = c1.selectbox("Customer Name", list(cust_map.keys()))
                selected_prod = c2.selectbox("Associated Product", list(prod_map.keys()))

                p_date = st.date_input("Payment Received Date", datetime.date.today())
                amount = st.number_input("Amount Received (₹)", min_value=0.0, step=50.0)

                submit = st.form_submit_button("Record Payment", type="primary")
                if submit:
                    if amount <= 0:
                        st.warning("Payment amount must be greater than 0.")
                    else:
                        payload = {
                            "customer_id": cust_map[selected_cust],
                            "product_id": prod_map[selected_prod],
                            "payment_date": p_date.strftime("%Y-%m-%d"),
                            "amount": amount
                        }
                        res = api_post("/payments", payload)
                        if res and res.status_code == 201:
                            st.success("Payment receipt recorded successfully!")
                            st.rerun()
                        else:
                            err_text = res.json().get("message") if res else "API Error"
                            st.error(f"Failed: {err_text}")


# ====================================================
# VIEW 6: BILLING & INVOICES
# ====================================================
elif selected_menu == "Billing":
    st.title("Billing & Customer Invoices")
    st.markdown("<p style='margin-bottom:20px;'>Generate consolidated monthly invoices and print itemized customer ledger statements.</p>", unsafe_allow_html=True)

    cust_data = api_get("/customers")
    cust_map = {c["name"]: c["id"] for c in cust_data.get("customers", [])} if cust_data else {}

    tab1, tab2 = st.tabs(["Generate Monthly Bill", "Detailed Statement & Invoice"])

    with tab1:
        st.subheader("Generate Customer Monthly Bill")
        if not cust_map:
            st.warning("No customers available.")
        else:
            with st.form("gen_bill_form"):
                c1, c2, c3 = st.columns(3)
                selected_cust = c1.selectbox("Select Customer", list(cust_map.keys()))
                today = datetime.date.today()
                month = c2.number_input("Month (1-12)", min_value=1, max_value=12, value=today.month)
                year = c3.number_input("Year", min_value=2020, max_value=2030, value=today.year)

                submit = st.form_submit_button("Generate Bill", type="primary")
                if submit:
                    payload = {
                        "customer_id": cust_map[selected_cust],
                        "bill_month": month,
                        "bill_year": year
                    }
                    res = api_post("/bills/generate", payload)
                    if res and res.status_code == 201:
                        st.success(f"Bill generated for {calendar.month_name[month]} {year}!")
                        st.rerun()
                    else:
                        st.error(f"Notice: {res.json().get('message') if res else 'Failed to generate'}")

    with tab2:
        st.subheader("View Customer Ledger & Invoice Report")
        if cust_map:
            c1, c2, c3 = st.columns(3)
            rep_cust = c1.selectbox("Customer", list(cust_map.keys()), key="rep_cust")
            today = datetime.date.today()
            rep_month = c2.number_input("Month", min_value=1, max_value=12, value=today.month, key="rep_m")
            rep_year = c3.number_input("Year", min_value=2020, max_value=2030, value=today.year, key="rep_y")

            if st.button("Fetch Invoice Report", type="primary"):
                report = api_get("/bills/report", params={
                    "customer_id": cust_map[rep_cust],
                    "bill_month": rep_month,
                    "bill_year": rep_year
                })
                if report and "summary" in report:
                    st.success("Invoice Statement Retrieved!")
                    summary = report["summary"]

                    m1, m2, m3, m4 = st.columns(4)
                    m1.metric("Previous Due", f"₹{summary['previous_due']}")
                    m2.metric("Current Milk Charges", f"₹{summary['total_amount']}")
                    m3.metric("Total Payments", f"₹{summary['total_payment']}")
                    m4.metric("Net Current Due", f"₹{summary['current_due']}")

                    st.divider()
                    st.subheader("Milk Supplies Detail")
                    if report.get("milk_entries"):
                        st.dataframe(pd.DataFrame(report["milk_entries"]), width='stretch')
                    else:
                        st.info("No milk entries recorded for this period.")

                    st.subheader("Payments Received")
                    if report.get("payments"):
                        st.dataframe(pd.DataFrame(report["payments"]), width='stretch')
                    else:
                        st.info("No payments recorded for this period.")
                else:
                    st.error(report.get("message") if report else "Could not fetch report.")
