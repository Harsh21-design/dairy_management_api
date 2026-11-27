"""
Cached data-fetching and business metric calculations for the Admin Dashboard.
"""

import datetime
import requests
import streamlit as st
from content import SHIFT_CUTOFF_HOUR, SURGE_THRESHOLD_PCT, OVERDUE_DAYS_THRESHOLD


def format_inr(amount: float) -> str:
    """Format a numeric amount with Indian (en-IN) comma grouping, e.g. ₹1,62,450."""
    val = round(float(amount or 0))
    neg = val < 0
    s = str(abs(val))
    if len(s) > 3:
        last3 = s[-3:]
        rest = s[:-3]
        groups = []
        while len(rest) > 2:
            groups.insert(0, rest[-2:])
            rest = rest[:-2]
        if rest:
            groups.insert(0, rest)
        formatted = ",".join(groups) + "," + last3
    else:
        formatted = s
    return f"{'-' if neg else ''}₹{formatted}"


@st.cache_data(ttl=60, show_spinner=False)
def fetch_endpoint_cached(api_base_url: str, endpoint: str, token: str):
    """Fetch JSON from Flask API with 60-second cache. Returns (data, error_msg)."""
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    try:
        res = requests.get(f"{api_base_url}{endpoint}", headers=headers, timeout=6)
        if res.status_code == 200:
            return res.json(), None
        return None, f"HTTP {res.status_code}"
    except Exception:
        return None, "Could not reach server"


def _parse_date(date_str: str):
    if not date_str:
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m-%d %I:%M:%S %p", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.datetime.strptime(str(date_str).strip(), fmt).date()
        except ValueError:
            continue
    return None


def _parse_datetime(dt_str: str):
    if not dt_str:
        return None
    for fmt in ("%Y-%m-%d %I:%M:%S %p", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(str(dt_str).strip(), fmt)
        except ValueError:
            continue
    return None


def compute_dashboard_metrics(customers: list, products: list, milk_entries: list, payments: list) -> dict:
    """Compute real KPIs, 7-day sparklines, product distribution, shifts, and insights."""
    today = datetime.date.today()
    yesterday = today - datetime.timedelta(days=1)
    last_7_dates = [today - datetime.timedelta(days=i) for i in range(6, -1, -1)]

    milk_by_day = {d: 0.0 for d in last_7_dates}
    rev_by_day = {d: 0.0 for d in last_7_dates}
    morning_by_day = {d: 0.0 for d in last_7_dates}

    milk_today = 0.0
    milk_yesterday = 0.0
    rev_today = 0.0
    rev_yesterday = 0.0
    morning_today = 0.0

    active_cust_this_month = set()
    active_cust_prev_month = set()

    prev_month_year = today.year if today.month > 1 else today.year - 1
    prev_month = today.month - 1 if today.month > 1 else 12

    prod_totals = {}
    cust_billed = {c.get("id"): float(c.get("opening_balance") or 0) for c in customers}
    cust_paid = {c.get("id"): 0.0 for c in customers}
    cust_last_pay_date = {}
    cust_first_entry_date = {}

    for m in milk_entries:
        m_qty = float(m.get("morning_qty") or 0)
        e_qty = float(m.get("evening_qty") or 0)
        qty = m_qty + e_qty
        amt = float(m.get("amount") or 0)
        edate = _parse_date(m.get("entry_date"))
        cid = m.get("customer_id")
        pname = m.get("product") or "Milk"

        prod_totals[pname] = prod_totals.get(pname, 0.0) + qty

        if cid in cust_billed:
            cust_billed[cid] += amt
        if cid is not None and edate:
            if cid not in cust_first_entry_date or edate < cust_first_entry_date[cid]:
                cust_first_entry_date[cid] = edate

        if edate == today:
            milk_today += qty
            rev_today += amt
            morning_today += m_qty
        elif edate == yesterday:
            milk_yesterday += qty
            rev_yesterday += amt

        if edate in milk_by_day:
            milk_by_day[edate] += qty
            rev_by_day[edate] += amt
            morning_by_day[edate] += m_qty

        if edate:
            if edate.year == today.year and edate.month == today.month:
                active_cust_this_month.add(cid)
            elif edate.year == prev_month_year and edate.month == prev_month:
                active_cust_prev_month.add(cid)

    # If today has 0 entries in sample DB, show total entries' average/latest day cleanly?
    # Keep strict today's values per spec ("today's total in liters", "today's total in rupees").
    for p in payments:
        cid = p.get("customer_id")
        amt = float(p.get("amount") or 0)
        pdate = _parse_date(p.get("payment_date"))
        if cid in cust_paid:
            cust_paid[cid] += amt
        if cid is not None and pdate:
            if cid not in cust_last_pay_date or pdate > cust_last_pay_date[cid]:
                cust_last_pay_date[cid] = pdate

    total_billed = sum(cust_billed.values())
    total_paid = sum(cust_paid.values())
    outstanding_dues = max(0.0, total_billed - total_paid)

    # Percentage deltas
    def pct_delta(curr: float, prev: float) -> float:
        if prev <= 0:
            return 100.0 if curr > 0 else 0.0
        return ((curr - prev) / prev) * 100.0

    milk_delta_pct = pct_delta(milk_today, milk_yesterday)
    rev_delta_pct = pct_delta(rev_today, rev_yesterday)
    cust_delta = len(active_cust_this_month) - len(active_cust_prev_month)

    # Dues delta vs 7 days ago (billed before last 7d minus paid before last 7d)
    cutoff_7 = today - datetime.timedelta(days=7)
    billed_7d_ago = sum(float(c.get("opening_balance") or 0) for c in customers) + sum(
        float(m.get("amount") or 0) for m in milk_entries
        if (_parse_date(m.get("entry_date")) or today) <= cutoff_7
    )
    paid_7d_ago = sum(
        float(p.get("amount") or 0) for p in payments
        if (_parse_date(p.get("payment_date")) or today) <= cutoff_7
    )
    dues_7d_ago = max(0.0, billed_7d_ago - paid_7d_ago)
    dues_delta_pct = pct_delta(outstanding_dues, dues_7d_ago)

    # Sparkline heights (normalize 7 days to 8..36 px)
    def to_heights(vals: list) -> list:
        mx = max(vals) if vals else 0
        if mx <= 0:
            return [8 for _ in vals]
        return [max(8, int((v / mx) * 36)) for v in vals]

    milk_7d_vals = [milk_by_day[d] for d in last_7_dates]
    rev_7d_vals = [rev_by_day[d] for d in last_7_dates]

    # Insights computation
    insights = []

    # 1. Morning Surge (>10% above 7-day morning average)
    past_morning = [morning_by_day[d] for d in last_7_dates[:-1] if morning_by_day[d] > 0]
    avg_morning = (sum(past_morning) / len(past_morning)) if past_morning else 0.0
    if avg_morning > 0 and morning_today > avg_morning * (1 + SURGE_THRESHOLD_PCT / 100.0):
        surge_pct = ((morning_today - avg_morning) / avg_morning) * 100.0
        insights.append({
            "severity": "info",
            "title": "Morning Surge Detected",
            "detail": f"Today's morning intake is {surge_pct:.1f}% above the 7-day average.",
            "target_nav": "Milk Entries",
        })

    # 2. Overdue accounts (>20 days unpaid)
    overdue_count = 0
    for cid, billed in cust_billed.items():
        due = billed - cust_paid.get(cid, 0.0)
        if due > 0:
            last_activity = cust_last_pay_date.get(cid) or cust_first_entry_date.get(cid)
            if last_activity and (today - last_activity).days > OVERDUE_DAYS_THRESHOLD:
                overdue_count += 1

    if overdue_count > 0:
        insights.append({
            "severity": "warning",
            "title": f"{overdue_count} Overdue Account{'s' if overdue_count != 1 else ''}",
            "detail": f"Dues unpaid for more than {OVERDUE_DAYS_THRESHOLD} days. Follow up in Payments.",
            "target_nav": "Payments",
        })

    # 3. Invoices Ready
    if active_cust_this_month:
        insights.append({
            "severity": "success",
            "title": "Invoices Ready",
            "detail": f"Shift records for {today.strftime('%B %Y')} are ready for monthly billing.",
            "target_nav": "Billing",
        })

    # Shift schedule status based on SHIFT_CUTOFF_HOUR
    now_hour = datetime.datetime.now().hour
    shifts = [
        {
            "time": "06:00 AM",
            "title": "Morning Collection",
            "status": "Done" if now_hour >= SHIFT_CUTOFF_HOUR else "Active",
        },
        {
            "time": "04:30 PM",
            "title": "Evening Dispatch",
            "status": "Done" if now_hour >= 20 else ("Active" if now_hour >= SHIFT_CUTOFF_HOUR else "Pending"),
        },
        {
            "time": "08:00 PM",
            "title": "Ledger Settlement",
            "status": "Active" if now_hour >= 20 else "Pending",
        },
    ]

    return {
        "milk_today": milk_today,
        "milk_delta_pct": milk_delta_pct,
        "milk_spark": to_heights(milk_7d_vals),
        "active_customers": len(active_cust_this_month) if active_cust_this_month else len(customers),
        "customers_delta": cust_delta,
        "revenue_today": rev_today,
        "revenue_delta_pct": rev_delta_pct,
        "revenue_spark": to_heights(rev_7d_vals),
        "outstanding_dues": outstanding_dues,
        "dues_delta_pct": dues_delta_pct,
        "prod_totals": prod_totals,
        "shifts": shifts,
        "insights": insights,
    }
