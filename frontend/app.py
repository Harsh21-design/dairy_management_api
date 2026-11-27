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

from styles import get_theme_css, render_mini_sparkline, render_page_header
from content import DASHBOARD_COPY, DISABLE_MOTION
from components.navbar import render_navbar
from components.hero import render_hero
from components.stats_strip import render_stats_strip
from components.feature_grid import render_feature_grid
from components.footer import render_footer
from components.login_page import render_login_page
from components.theme_toggle import sync_theme_storage
from components.dashboard_data import fetch_endpoint_cached, compute_dashboard_metrics
from components.dashboard_header import render_dashboard_header
from components.kpi_cards import render_kpi_cards
from components.product_donut import render_product_donut
from components.shift_schedule import render_shift_schedule
from components.smart_insights import render_smart_insights
from components.recent_activity import render_recent_activity
from components.data_table import render_data_table
from components.tabs import render_tabs
from components.states import render_empty_state, render_error_card, render_skeleton
from components.formatters import (
    MILK_ENTRY_COLUMNS,
    CUSTOMER_COLUMNS,
    PRODUCT_COLUMNS,
    PAYMENT_COLUMNS,
    format_inr,
)

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:5000")

st.set_page_config(
    page_title="My Dairy App — Dairy Management Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ────────────────────────────────────────────────────
# Session State & Query Param Routing
# ────────────────────────────────────────────────────
for key, default in [
    ("authenticated", False),
    ("username",      ""),
    ("access_token",  ""),
    ("user_info",     {}),
    ("landing_view",  "home"),
    ("theme",         "dark"),
    ("active_nav_index", 0),
]:
    if key not in st.session_state:
        st.session_state[key] = default

qp_theme = st.query_params.get("theme")
theme_explicitly_set = False
if qp_theme in ("light", "dark"):
    st.session_state["theme"] = qp_theme
    theme_explicitly_set = True

qp_page = st.query_params.get("page")
if st.session_state["authenticated"]:
    if qp_page == "admin/login":
        st.query_params.clear()
else:
    if qp_page == "admin/login":
        st.session_state["landing_view"] = "login"
    else:
        st.session_state["landing_view"] = "home"

is_landing_home = (not st.session_state["authenticated"]) and (st.session_state["landing_view"] == "home")
is_login_page   = (not st.session_state["authenticated"]) and (st.session_state["landing_view"] == "login")
motion_off      = DISABLE_MOTION or (st.query_params.get("motion") == "off")

# Apply active theme CSS design tokens & motion system
st.markdown(
    get_theme_css(
        st.session_state["theme"],
        is_landing_home=is_landing_home,
        is_login_page=is_login_page,
        disable_motion=motion_off,
    ),
    unsafe_allow_html=True,
)

# Sync localStorage & system preference
sync_theme_storage(st.session_state["theme"], explicitly_set=theme_explicitly_set)


# ────────────────────────────────────────────────────
# API Helpers
# ────────────────────────────────────────────────────
def get_auth_headers():
    token = st.session_state.get("access_token")
    return {"Authorization": f"Bearer {token}"} if token else {}

def api_get(endpoint, params=None):
    try:
        res = requests.get(
            f"{API_BASE_URL}{endpoint}",
            params=params,
            headers=get_auth_headers(),
            timeout=5
        )
        if res.status_code == 200:
            return res.json()
    except Exception:
        pass
    return None

def api_post(endpoint, json_data):
    try:
        return requests.post(
            f"{API_BASE_URL}{endpoint}",
            json=json_data,
            headers=get_auth_headers(),
            timeout=5
        )
    except Exception:
        return None


# ────────────────────────────────────────────────────
# Column rename maps for clean table display
# ────────────────────────────────────────────────────
MILK_COL_RENAME = {
    "id": "ID", "entry_date": "Date", "customer_name": "Customer",
    "product": "Product", "morning_qty": "AM (L)", "evening_qty": "PM (L)",
    "amount": "Total (₹)", "rate": "Rate", "created_at": "Logged At"
}
CUSTOMER_COL_RENAME = {
    "id": "ID", "name": "Name", "mobile": "Mobile",
    "address": "Address", "opening_balance": "Opening Bal. (₹)"
}
PRODUCT_COL_RENAME = {
    "id": "ID", "name": "Product Name", "unit": "Unit", "rate": "Rate (₹)"
}
PAYMENT_COL_RENAME = {
    "id": "ID", "payment_date": "Date", "customer_name": "Customer",
    "product": "Product", "amount": "Amount (₹)", "created_at": "Recorded At"
}


def clean_df(df: pd.DataFrame, rename_map: dict) -> pd.DataFrame:
    """Rename columns that exist in the dataframe using the given map."""
    existing = {k: v for k, v in rename_map.items() if k in df.columns}
    df = df.rename(columns=existing)
    # Only show known columns that exist
    ordered = [v for k, v in rename_map.items() if k in rename_map and v in df.columns]
    return df[ordered] if ordered else df


# ====================================================
# SCENARIO 1: PUBLIC — LANDING & LOGIN
# ====================================================
if not st.session_state["authenticated"]:

    # ── VIEW A: LOGIN ────────────────────────────────
    if st.session_state["landing_view"] == "login":
        render_login_page(st.session_state["theme"], API_BASE_URL)

    # ── VIEW B: RESPONSIVE LANDING HOME ──────────────
    else:
        landing_html = "".join([
            render_navbar(st.session_state["theme"], is_login_view=False),
            "<main>",
            render_hero(),
            render_stats_strip(),
            render_feature_grid(),
            "</main>",
            render_footer(),
        ])
        st.markdown(landing_html, unsafe_allow_html=True)

    st.stop()


# ====================================================
# SCENARIO 2: AUTHENTICATED ADMIN DASHBOARD
# ====================================================

# ── Sidebar Navigation ───────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="brand-logo-container">
        <div class="brand-logo-icon">M</div>
        <div class="brand-logo-title">My Dairy <span>App</span></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='font-size:0.72rem; font-weight:700; color:#607966; letter-spacing:1.2px; margin-bottom:8px; padding-left:4px;'>OPERATIONS</div>",
                unsafe_allow_html=True)

    nav_options = ["Dashboard", "Milk Entries", "Customers", "Products", "Payments", "Billing"]
    pending_nav = st.session_state.pop("pending_nav", None)
    if pending_nav in nav_options:
        st.session_state["active_nav_index"] = nav_options.index(pending_nav)

    selected_menu = option_menu(
        menu_title=None,
        options=nav_options,
        icons=["grid-fill", "droplet-fill", "people-fill", "box-seam-fill", "credit-card-fill", "receipt-cutoff"],
        default_index=st.session_state.get("active_nav_index", 0),
        orientation="vertical",
        styles={
            "container":        {"padding": "0px", "background": "transparent"},
            "icon":             {"font-size": "15px", "margin-right": "10px"},
            "nav-link":         {
                "font-size": "0.9rem", "font-weight": "600", "padding": "10px 14px",
                "margin": "3px 0", "border-radius": "12px", "color": "#A1B8A6",
                "text-align": "left", "transition": "all 0.18s ease"
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #84CC16 0%, #22C55E 100%)",
                "color": "#060D08", "font-weight": "700",
                "box-shadow": "0 4px 16px rgba(132,204,22,0.4)"
            },
        }
    )

    st.markdown("<div style='height:30px;'></div>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color:rgba(132,204,22,0.12); margin:0 0 16px 0;'>", unsafe_allow_html=True)

    # User profile card
    user_name = st.session_state.get("user_info", {}).get("full_name") or st.session_state.get("username", "Admin")
    role_name = st.session_state.get("user_info", {}).get("role", "admin").capitalize()
    initials = (user_name[:2]).upper()

    st.markdown(f"""
    <div style="display:flex; align-items:center; gap:10px; padding:10px 8px;
        border-radius:14px; background:rgba(132,204,22,0.06);
        border:1px solid rgba(132,204,22,0.14); margin-bottom:12px;">
        <div style="width:36px; height:36px; border-radius:50%;
            background:linear-gradient(135deg,#84CC16 0%,#16A34A 100%);
            display:flex; align-items:center; justify-content:center;
            color:#070D09; font-weight:800; font-size:0.9rem;
            font-family:'Space Grotesk',sans-serif; flex-shrink:0;">{initials}</div>
        <div style="flex-grow:1; min-width:0;">
            <div style="font-size:0.85rem; font-weight:700; color:#F4FAF5;
                white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">{user_name}</div>
            <div style="font-size:0.75rem; color:#84CC16; font-weight:600;">{role_name}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Sign Out", key="sidebar_logout_btn", use_container_width=True):
        for k in ["authenticated", "username", "access_token", "user_info"]:
            st.session_state[k] = False if k == "authenticated" else ({} if k == "user_info" else "")
        st.session_state["landing_view"] = "home"
        st.rerun()


# ── Top Admin Header Bar ─────────────────────────────
if "_last_updated" not in st.session_state:
    st.session_state["_last_updated"] = datetime.datetime.now().strftime("%H:%M")

render_dashboard_header(
    current_theme=st.session_state["theme"],
    user_info=st.session_state.get("user_info", {}),
    last_updated_str=st.session_state["_last_updated"],
)

st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)


# ====================================================
# VIEW 1: EXECUTIVE DASHBOARD
# ====================================================
if selected_menu == "Dashboard":

    st.markdown(render_page_header(
        DASHBOARD_COPY["title"],
        DASHBOARD_COPY["subtitle"],
    ), unsafe_allow_html=True)

    token = st.session_state.get("access_token", "")

    with st.spinner("Loading dashboard metrics..."):
        cust_data, cust_err = fetch_endpoint_cached(API_BASE_URL, "/customers", token)
        prod_data, prod_err = fetch_endpoint_cached(API_BASE_URL, "/products", token)
        milk_data, milk_err = fetch_endpoint_cached(API_BASE_URL, "/milk-entries", token)
        pay_data, pay_err   = fetch_endpoint_cached(API_BASE_URL, "/payments", token)

    errors = [
        (name, err) for name, err in [
            ("Customers", cust_err),
            ("Products", prod_err),
            ("Milk Entries", milk_err),
            ("Payments", pay_err),
        ] if err
    ]
    if errors:
        err_labels = ", ".join(f"{n} ({e})" for n, e in errors)
        st.markdown(
            f'<div class="error-panel-card" role="alert">Some data could not be loaded: {err_labels}</div>',
            unsafe_allow_html=True,
        )
        if st.button("Retry Failed Requests", key="dash_retry_btn"):
            st.cache_data.clear()
            st.rerun()

    c_list   = cust_data.get("customers", [])          if cust_data else []
    p_list   = prod_data.get("products", [])            if prod_data else []
    m_list   = milk_data.get("milk_entries", [])        if milk_data else []
    pay_list = pay_data.get("payment_entries", [])      if pay_data  else []

    metrics = compute_dashboard_metrics(c_list, p_list, m_list, pay_list)

    # ── ROW 1: 4 KPI Cards ──────────────────────────
    render_kpi_cards(metrics)

    # ── ROW 2: Donut Chart + Shift Schedule + Insights ──
    chart_col, sched_col, insight_col = st.columns([3.4, 3.3, 3.3])

    with chart_col:
        render_product_donut(metrics["prod_totals"], st.session_state["theme"])

    with sched_col:
        render_shift_schedule(metrics["shifts"])

    with insight_col:
        render_smart_insights(metrics["insights"])

    # ── ROW 3: Recent Activity Table ─────────────────
    render_recent_activity(m_list)


# ====================================================
# VIEW 2: MILK ENTRIES
# ====================================================
elif selected_menu == "Milk Entries":
    st.markdown('<div class="page-enter">', unsafe_allow_html=True)
    st.markdown(render_page_header(
        "Milk Entries",
        "Record and review morning & evening milk deliveries per customer."
    ), unsafe_allow_html=True)

    token = st.session_state.get("access_token", "")
    cust_data, cust_err = fetch_endpoint_cached(API_BASE_URL, "/customers", token)
    prod_data, prod_err = fetch_endpoint_cached(API_BASE_URL, "/products", token)
    cust_map = {c["name"]: c["id"] for c in cust_data.get("customers", [])} if cust_data else {}
    prod_map = {p["name"]: p["id"] for p in prod_data.get("products", [])} if prod_data else {}

    active_tab = render_tabs(["All Entries", "New Entry"], key_prefix="milk")

    if active_tab == 0:
        entries, entries_err = fetch_endpoint_cached(API_BASE_URL, "/milk-entries", token)
        if entries_err:
            if render_error_card(f"Failed to load milk entries ({entries_err}).", retry_key="retry_milk"):
                st.cache_data.clear()
                st.rerun()
        else:
            rows = entries.get("milk_entries", []) if entries else []
            render_data_table(
                columns=MILK_ENTRY_COLUMNS,
                rows=rows,
                table_id="milk_entries",
                default_sort=("created_at", "desc"),
                empty_text="No entries logged yet.",
                empty_hint="Switch to the 'New Entry' tab to log your first shift delivery.",
                caption="Milk supply entries",
            )
    else:
        st.markdown("""
        <div class="form-section-title">Log Shift Delivery</div>
        <div class="form-section-desc">Select a customer, product, date, and enter quantities for morning and evening shifts.</div>
        """, unsafe_allow_html=True)

        if not cust_map or not prod_map:
            render_empty_state("M", "Setup Required", "Add at least 1 customer and 1 product before logging milk entries.")
        else:
            with st.form("add_milk_entry_form"):
                c1, c2 = st.columns(2)
                selected_cust = c1.selectbox("Customer", list(cust_map.keys()))
                selected_prod = c2.selectbox("Product", list(prod_map.keys()))
                entry_date = st.date_input("Delivery Date", datetime.date.today())
                q1, q2 = st.columns(2)
                m_qty = q1.number_input("Morning Quantity (L)", min_value=0.0, step=0.5)
                e_qty = q2.number_input("Evening Quantity (L)", min_value=0.0, step=0.5)
                submit = st.form_submit_button("Save Entry", type="primary")
                if submit:
                    if m_qty == 0 and e_qty == 0:
                        st.warning("Enter at least one quantity (morning or evening).")
                    else:
                        payload = {
                            "customer_id": cust_map[selected_cust],
                            "product_id":  prod_map[selected_prod],
                            "entry_date":  entry_date.strftime("%Y-%m-%d"),
                            "morning_qty": m_qty,
                            "evening_qty": e_qty,
                        }
                        res = api_post("/milk-entries", payload)
                        if res and res.status_code == 201:
                            st.cache_data.clear()
                            st.success("Entry saved successfully!")
                            st.rerun()
                        else:
                            render_error_card(f"Failed: {res.json().get('message') if res else 'API error'}", retry_key="retry_post_milk")
    st.markdown('</div>', unsafe_allow_html=True)


# ====================================================
# VIEW 3: CUSTOMERS
# ====================================================
elif selected_menu == "Customers":
    st.markdown('<div class="page-enter">', unsafe_allow_html=True)
    st.markdown(render_page_header(
        "Customers",
        "Manage customer accounts, delivery addresses, and opening balance passbooks."
    ), unsafe_allow_html=True)

    token = st.session_state.get("access_token", "")
    active_tab = render_tabs(["Directory", "Add Customer"], key_prefix="customers")

    if active_tab == 0:
        data, err = fetch_endpoint_cached(API_BASE_URL, "/customers", token)
        if err:
            if render_error_card(f"Failed to load customers ({err}).", retry_key="retry_cust"):
                st.cache_data.clear()
                st.rerun()
        else:
            custs = data.get("customers", []) if data else []
            if custs:
                search = st.text_input("Search by name or phone", placeholder="Type to filter...")
                if search:
                    custs = [
                        c for c in custs
                        if search.lower() in str(c.get("name", "")).lower() or search in str(c.get("mobile", ""))
                    ]
            render_data_table(
                columns=CUSTOMER_COLUMNS,
                rows=custs,
                table_id="customers",
                default_sort=("id", "asc"),
                empty_text="No customers found.",
                empty_hint="Switch to 'Add Customer' to register a customer account.",
                caption="Customer directory",
            )
    else:
        st.markdown("""
        <div class="form-section-title">Register New Customer</div>
        <div class="form-section-desc">Add a customer's name, contact, and optional opening balance for pre-existing dues.</div>
        """, unsafe_allow_html=True)

        with st.form("add_customer_form"):
            c1, c2 = st.columns(2)
            name    = c1.text_input("Full Name", placeholder="Customer name")
            mobile  = c2.text_input("Mobile Number", placeholder="10-digit number")
            address = st.text_area("Delivery Address", placeholder="Street, Area, Landmark")
            balance = st.number_input("Opening Balance (₹)", min_value=0.0, step=10.0,
                                      help="Set this if the customer has pre-existing dues")
            submit  = st.form_submit_button("Add Customer", type="primary")
            if submit:
                if not name or not mobile:
                    st.warning("Name and mobile number are required.")
                else:
                    res = api_post("/customers", {
                        "name": name.strip(), "mobile": mobile.strip(),
                        "address": address.strip(), "opening_balance": balance
                    })
                    if res and res.status_code == 201:
                        st.cache_data.clear()
                        st.success(f"Customer '{name}' added successfully!")
                        st.rerun()
                    else:
                        render_error_card("Failed to add customer. Please try again.", retry_key="retry_post_cust")
    st.markdown('</div>', unsafe_allow_html=True)


# ====================================================
# VIEW 4: PRODUCTS
# ====================================================
elif selected_menu == "Products":
    st.markdown('<div class="page-enter">', unsafe_allow_html=True)
    st.markdown(render_page_header(
        "Product Catalog",
        "Define dairy products, units of measure, and per-unit selling rates."
    ), unsafe_allow_html=True)

    token = st.session_state.get("access_token", "")
    active_tab = render_tabs(["All Products", "Add Product"], key_prefix="products")

    if active_tab == 0:
        data, err = fetch_endpoint_cached(API_BASE_URL, "/products", token)
        if err:
            if render_error_card(f"Failed to load products ({err}).", retry_key="retry_prod"):
                st.cache_data.clear()
                st.rerun()
        else:
            rows = data.get("products", []) if data else []
            render_data_table(
                columns=PRODUCT_COLUMNS,
                rows=rows,
                table_id="products",
                default_sort=("id", "asc"),
                empty_text="No products in catalog.",
                empty_hint="Switch to 'Add Product' to create your first dairy product.",
                caption="Product catalog",
            )
    else:
        st.markdown("""
        <div class="form-section-title">Add New Product</div>
        <div class="form-section-desc">Create a product entry with its unit and rate. This will be used when logging milk deliveries.</div>
        """, unsafe_allow_html=True)

        with st.form("add_product_form"):
            c1, c2 = st.columns(2)
            name = c1.text_input("Product Name", placeholder="e.g. Cow Milk, Buffalo Milk, Ghee")
            unit = c2.selectbox("Unit", ["Liter", "Kg", "Packet"])
            rate = st.number_input("Rate per Unit (₹)", min_value=0.0, step=1.0)
            submit = st.form_submit_button("Save Product", type="primary")
            if submit:
                if not name:
                    st.warning("Product name is required.")
                else:
                    res = api_post("/products", {"name": name.strip(), "unit": unit, "rate": rate})
                    if res and res.status_code == 201:
                        st.cache_data.clear()
                        st.success(f"Product '{name}' saved!")
                        st.rerun()
                    else:
                        render_error_card("Could not save product. Please try again.", retry_key="retry_post_prod")
    st.markdown('</div>', unsafe_allow_html=True)


# ====================================================
# VIEW 5: PAYMENTS
# ====================================================
elif selected_menu == "Payments":
    st.markdown('<div class="page-enter">', unsafe_allow_html=True)
    st.markdown(render_page_header(
        "Payments",
        "Record customer payments — cash or UPI. Balance updates automatically."
    ), unsafe_allow_html=True)

    token = st.session_state.get("access_token", "")
    cust_data, _ = fetch_endpoint_cached(API_BASE_URL, "/customers", token)
    prod_data, _ = fetch_endpoint_cached(API_BASE_URL, "/products", token)
    cust_map = {c["name"]: c["id"] for c in cust_data.get("customers", [])} if cust_data else {}
    prod_map = {p["name"]: p["id"] for p in prod_data.get("products", [])} if prod_data else {}

    active_tab = render_tabs(["Payment History", "Record Payment"], key_prefix="payments")

    if active_tab == 0:
        payments, err = fetch_endpoint_cached(API_BASE_URL, "/payments", token)
        if err:
            if render_error_card(f"Failed to load payments ({err}).", retry_key="retry_pay"):
                st.cache_data.clear()
                st.rerun()
        else:
            rows = payments.get("payment_entries", []) if payments else []
            render_data_table(
                columns=PAYMENT_COLUMNS,
                rows=rows,
                table_id="payments",
                default_sort=("created_at", "desc"),
                empty_text="No payments recorded.",
                empty_hint="Switch to 'Record Payment' to log a customer's payment.",
                caption="Payment history",
            )
    else:
        st.markdown("""
        <div class="form-section-title">Record a Payment</div>
        <div class="form-section-desc">Select the customer, enter the amount received, and confirm. The customer's balance will adjust immediately.</div>
        """, unsafe_allow_html=True)

        if not cust_map or not prod_map:
            render_empty_state("R", "Setup Required", "Add customers and products first before recording payments.")
        else:
            with st.form("add_payment_form"):
                c1, c2 = st.columns(2)
                selected_cust = c1.selectbox("Customer", list(cust_map.keys()))
                selected_prod = c2.selectbox("Product", list(prod_map.keys()))
                p_date  = st.date_input("Payment Date", datetime.date.today())
                amount  = st.number_input("Amount Received (₹)", min_value=0.0, step=50.0)
                submit  = st.form_submit_button("Record Payment", type="primary")
                if submit:
                    if amount <= 0:
                        st.warning("Amount must be greater than 0.")
                    else:
                        payload = {
                            "customer_id": cust_map[selected_cust],
                            "product_id":  prod_map[selected_prod],
                            "payment_date": p_date.strftime("%Y-%m-%d"),
                            "amount": amount
                        }
                        res = api_post("/payments", payload)
                        if res and res.status_code == 201:
                            st.cache_data.clear()
                            st.success("Payment recorded successfully!")
                            st.rerun()
                        else:
                            err_msg = res.json().get("message") if res else "API Error"
                            render_error_card(f"Failed: {err_msg}", retry_key="retry_post_pay")
    st.markdown('</div>', unsafe_allow_html=True)


# ====================================================
# VIEW 6: BILLING & INVOICES
# ====================================================
elif selected_menu == "Billing":
    st.markdown('<div class="page-enter">', unsafe_allow_html=True)
    st.markdown(render_page_header(
        "Billing & Invoices",
        "Generate monthly customer bills and view detailed ledger statements."
    ), unsafe_allow_html=True)

    token = st.session_state.get("access_token", "")
    cust_data, _ = fetch_endpoint_cached(API_BASE_URL, "/customers", token)
    cust_map = {c["name"]: c["id"] for c in cust_data.get("customers", [])} if cust_data else {}

    active_tab = render_tabs(["Generate Bill", "View Invoice"], key_prefix="billing")

    if active_tab == 0:
        st.markdown("""
        <div class="form-section-title">Generate Monthly Bill</div>
        <div class="form-section-desc">Select a customer and billing period. The system will aggregate all deliveries and payments for that month.</div>
        """, unsafe_allow_html=True)

        if not cust_map:
            render_empty_state("I", "No Customers Found", "Add customers first before generating bills.")
        else:
            with st.form("gen_bill_form"):
                c1, c2, c3 = st.columns(3)
                selected_cust = c1.selectbox("Customer", list(cust_map.keys()))
                today = datetime.date.today()
                month = c2.number_input("Month (1–12)", min_value=1, max_value=12, value=today.month)
                year  = c3.number_input("Year", min_value=2020, max_value=2030, value=today.year)
                submit = st.form_submit_button("Generate Bill", type="primary")
                if submit:
                    res = api_post("/bills/generate", {
                        "customer_id": cust_map[selected_cust],
                        "bill_month": month, "bill_year": year
                    })
                    if res and res.status_code == 201:
                        st.cache_data.clear()
                        st.success(f"Bill generated for {calendar.month_name[month]} {year}!")
                        st.rerun()
                    else:
                        render_error_card(f"{res.json().get('message') if res else 'Failed to generate bill.'}", retry_key="retry_gen_bill")
    else:
        st.markdown("""
        <div class="form-section-title">Customer Invoice Report</div>
        <div class="form-section-desc">Select a customer and period to view their detailed statement with all deliveries and payments.</div>
        """, unsafe_allow_html=True)

        if cust_map:
            c1, c2, c3 = st.columns(3)
            rep_cust  = c1.selectbox("Customer", list(cust_map.keys()), key="rep_cust")
            today     = datetime.date.today()
            rep_month = c2.number_input("Month", min_value=1, max_value=12, value=today.month, key="rep_m")
            rep_year  = c3.number_input("Year", min_value=2020, max_value=2030, value=today.year, key="rep_y")

            if st.button("Fetch Report", type="primary"):
                report = api_get("/bills/report", params={
                    "customer_id": cust_map[rep_cust],
                    "bill_month":  rep_month,
                    "bill_year":   rep_year
                })
                if report and "summary" in report:
                    summary = report["summary"]
                    m1, m2, m3, m4 = st.columns(4)
                    m1.metric("Previous Due",         format_inr(summary["previous_due"]))
                    m2.metric("Current Milk Charges", format_inr(summary["total_amount"]))
                    m3.metric("Total Payments",       format_inr(summary["total_payment"]))
                    m4.metric("Net Amount Due",       format_inr(summary["current_due"]))

                    st.divider()

                    st.markdown("<div style='font-weight:700; font-size:1rem; margin-bottom:10px;'>Milk Deliveries</div>",
                                unsafe_allow_html=True)
                    render_data_table(
                        columns=MILK_ENTRY_COLUMNS,
                        rows=report.get("milk_entries", []),
                        table_id="invoice_milk",
                        default_sort=("created_at", "desc"),
                        empty_text="No deliveries this period.",
                        caption="Invoice milk deliveries",
                    )

                    st.markdown("<div style='font-weight:700; font-size:1rem; margin:20px 0 10px 0;'>Payments Received</div>",
                                unsafe_allow_html=True)
                    render_data_table(
                        columns=PAYMENT_COLUMNS,
                        rows=report.get("payments", []),
                        table_id="invoice_payments",
                        default_sort=("created_at", "desc"),
                        empty_text="No payments this period.",
                        caption="Invoice payments received",
                    )
                else:
                    render_error_card(
                        report.get("message") if report else "Could not fetch report. Try generating the bill first.",
                        retry_key="retry_fetch_bill",
                    )
        else:
            render_empty_state("I", "No Customers Found", "Add customers first.")
    st.markdown('</div>', unsafe_allow_html=True)
