"""
Shared formatting utilities & Column Naming Dictionary for My Dairy App.
Enforces consistent labels, dates, times, liters, and Indian Rupee (en-IN) formatting everywhere.
"""

import datetime


def parse_date(date_str):
    if not date_str:
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m-%d %I:%M:%S %p", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.datetime.strptime(str(date_str).strip(), fmt).date()
        except ValueError:
            continue
    return None


def parse_datetime(dt_str):
    if not dt_str:
        return None
    for fmt in ("%Y-%m-%d %I:%M:%S %p", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(str(dt_str).strip(), fmt)
        except ValueError:
            continue
    return None


def format_date_short(val) -> str:
    """Format date as '27 Nov 2026'."""
    d = parse_date(val)
    return d.strftime("%d %b %Y") if d else (str(val) if val else "-")


def format_datetime_short(val) -> str:
    """Format date-time as '27 Nov 2026, 07:03 PM'."""
    dt = parse_datetime(val)
    return dt.strftime("%d %b %Y, %I:%M %p") if dt else (str(val) if val else "-")


def format_inr(amount) -> str:
    """Format currency with Indian (en-IN) grouping, e.g. ₹1,62,450."""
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


def format_liters(val) -> str:
    """Format liters with one decimal place, e.g. 2.0."""
    return f"{float(val or 0):.1f}"


# ────────────────────────────────────────────────────
# Standard Column Definitions (Column Naming Dictionary)
# ────────────────────────────────────────────────────
MILK_ENTRY_COLUMNS = [
    {"key": "id", "label": "ID", "align": "right", "sortable": True},
    {"key": "entry_date", "label": "Date", "align": "left", "format": format_date_short, "sortable": True},
    {"key": "customer_name", "label": "Customer", "align": "left", "sortable": True},
    {"key": "product", "label": "Product", "align": "left", "sortable": True},
    {"key": "morning_qty", "label": "AM (L)", "align": "right", "format": format_liters, "sortable": True},
    {"key": "evening_qty", "label": "PM (L)", "align": "right", "format": format_liters, "sortable": True},
    {"key": "amount", "label": "Total (₹)", "align": "right", "format": format_inr, "sortable": True},
    {"key": "rate", "label": "Rate", "align": "right", "format": format_inr, "sortable": True},
    {"key": "created_at", "label": "Logged At", "align": "left", "format": format_datetime_short, "sortable": True},
]

CUSTOMER_COLUMNS = [
    {"key": "id", "label": "ID", "align": "right", "sortable": True},
    {"key": "name", "label": "Customer", "align": "left", "sortable": True},
    {"key": "mobile", "label": "Mobile", "align": "left", "sortable": True},
    {"key": "address", "label": "Address", "align": "left", "sortable": False},
    {"key": "opening_balance", "label": "Amount (₹)", "align": "right", "format": format_inr, "sortable": True},
]

PRODUCT_COLUMNS = [
    {"key": "id", "label": "ID", "align": "right", "sortable": True},
    {"key": "name", "label": "Product", "align": "left", "sortable": True},
    {"key": "unit", "label": "Unit", "align": "left", "sortable": True},
    {"key": "rate", "label": "Rate (₹)", "align": "right", "format": format_inr, "sortable": True},
]

PAYMENT_COLUMNS = [
    {"key": "id", "label": "ID", "align": "right", "sortable": True},
    {"key": "payment_date", "label": "Date", "align": "left", "format": format_date_short, "sortable": True},
    {"key": "customer_name", "label": "Customer", "align": "left", "sortable": True},
    {"key": "product", "label": "Product", "align": "left", "sortable": True},
    {"key": "amount", "label": "Amount (₹)", "align": "right", "format": format_inr, "sortable": True},
    {"key": "created_at", "label": "Logged At", "align": "left", "format": format_datetime_short, "sortable": True},
]
