"""
Shared DataTable component for My Dairy App.
Used for Recent Activity, Milk Entries, Customers, Products, Payments, and Invoices.
"""

import html
import streamlit as st
from .formatters import parse_datetime, parse_date
from .states import render_empty_state, render_skeleton
from .utils import clean_html


def _sort_rows(rows: list, sort_key: str, sort_dir: str) -> list:
    if not sort_key or not rows:
        return rows

    def key_fn(row):
        val = row.get(sort_key)
        if val is None:
            return (1, "")
        # Numeric check
        if isinstance(val, (int, float)):
            return (0, float(val))
        # Datetime / Date check
        if sort_key in ("created_at", "logged_at"):
            dt = parse_datetime(val)
            if dt:
                return (0, dt.timestamp())
        if sort_key in ("entry_date", "payment_date", "date"):
            d = parse_date(val)
            if d:
                return (0, d.toordinal())
        try:
            return (0, float(val))
        except (ValueError, TypeError):
            return (0, str(val).lower())

    return sorted(rows, key=key_fn, reverse=(sort_dir == "desc"))


def render_data_table(
    columns: list,
    rows: list,
    table_id: str,
    row_key: str = "id",
    default_sort: tuple = ("created_at", "desc"),
    empty_text: str = "No records found.",
    empty_hint: str = "",
    loading: bool = False,
    caption: str = "Data table",
    max_rows: int = 0,
) -> None:
    """
    Render the standardized DataTable component.
    columns: list of {"key", "label", "align" ('left'|'right'|'center'), "format" (optional), "sortable" (bool)}
    """
    if loading:
        render_skeleton(variant="table", rows=5)
        return

    if not rows:
        render_empty_state("D", empty_text, empty_hint)
        return

    # Sort state per table_id
    sort_state_key = f"_dt_sort_{table_id}"
    if sort_state_key not in st.session_state:
        st.session_state[sort_state_key] = default_sort

    # Check if user clicked a sort header link
    qp_sort = st.query_params.get(f"sort_{table_id}")
    qp_dir = st.query_params.get(f"dir_{table_id}")
    if qp_sort and qp_dir in ("asc", "desc"):
        st.session_state[sort_state_key] = (qp_sort, qp_dir)

    active_sort_key, active_sort_dir = st.session_state[sort_state_key]
    sorted_rows = _sort_rows(rows, active_sort_key, active_sort_dir)
    if max_rows > 0:
        sorted_rows = sorted_rows[:max_rows]

    # Build header cells with accessible sort buttons & aria-sort
    th_cells = []
    for col in columns:
        ckey = col["key"]
        clabel = html.escape(col["label"])
        align = col.get("align", "left")
        sortable = col.get("sortable", True)
        align_cls = f"align-{align}"

        if sortable:
            is_active = (active_sort_key == ckey)
            next_dir = "asc" if (is_active and active_sort_dir == "desc") else "desc"
            aria_sort = (
                "ascending" if (is_active and active_sort_dir == "asc")
                else ("descending" if (is_active and active_sort_dir == "desc") else "none")
            )
            arrow = " ↑" if (is_active and active_sort_dir == "asc") else (" ↓" if (is_active and active_sort_dir == "desc") else "")
            th_cells.append(
                f'<th scope="col" class="{align_cls}" aria-sort="{aria_sort}">'
                f'<a href="?sort_{table_id}={ckey}&dir_{table_id}={next_dir}" target="_self" '
                f'class="dt-sort-btn" aria-label="Sort by {clabel} {next_dir}">'
                f'{clabel}<span class="dt-sort-arrow" aria-hidden="true">{arrow}</span>'
                f'</a>'
                f'</th>'
            )
        else:
            th_cells.append(f'<th scope="col" class="{align_cls}">{clabel}</th>')

    # Build body rows with stagger index
    tr_rows = []
    for idx, r in enumerate(sorted_rows):
        rk = html.escape(str(r.get(row_key, idx)))
        tds = []
        for col in columns:
            ckey = col["key"]
            align = col.get("align", "left")
            fmt_fn = col.get("format")
            raw_val = r.get(ckey)
            display_val = fmt_fn(raw_val) if fmt_fn else (str(raw_val) if raw_val not in (None, "") else "-")
            tds.append(f'<td class="align-{align}">{html.escape(display_val)}</td>')
        tr_rows.append(
            f'<tr data-row-key="{rk}" class="dt-row" style="--stagger-i:{min(idx, 12)};">{"".join(tds)}</tr>'
        )

    table_html = clean_html(f"""
    <div class="dt-container">
        <table class="dt-table">
            <caption class="sr-only">{html.escape(caption)}</caption>
            <thead>
                <tr>{''.join(th_cells)}</tr>
            </thead>
            <tbody>
                {''.join(tr_rows)}
            </tbody>
        </table>
    </div>
    """)
    st.markdown(table_html, unsafe_allow_html=True)
