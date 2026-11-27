"""
ThemeToggle component & localStorage/system-preference sync helper.
"""

import streamlit.components.v1 as components


def render_theme_toggle(current_theme: str, page_param: str = "") -> str:
    """
    Render the theme toggle button link.
    Displays the opposite mode label ("Dark" in light mode, "Light" in dark mode).
    """
    next_theme = "light" if current_theme == "dark" else "dark"
    label = "Light" if current_theme == "dark" else "Dark"
    page_qs = f"&page={page_param}" if page_param else ""
    aria = f"Switch to {next_theme} mode"

    return (
        f'<a href="?theme={next_theme}{page_qs}" target="_self" '
        f'class="btn-theme-toggle" aria-label="{aria}">{label}</a>'
    )


def sync_theme_storage(current_theme: str, explicitly_set: bool) -> None:
    """
    Persist theme choice to localStorage and sync system preference on first visit.
    """
    if explicitly_set:
        components.html(
            f"""
            <script>
                try {{
                    window.parent.localStorage.setItem('my-dairy-theme', '{current_theme}');
                }} catch (e) {{}}
            </script>
            """,
            height=0,
            width=0,
        )
    else:
        components.html(
            f"""
            <script>
                try {{
                    var stored = window.parent.localStorage.getItem('my-dairy-theme');
                    var preferred = stored || (window.parent.matchMedia && window.parent.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
                    if (preferred && preferred !== '{current_theme}') {{
                        var url = new URL(window.parent.location.href);
                        if (!url.searchParams.get('theme')) {{
                            url.searchParams.set('theme', preferred);
                            window.parent.location.replace(url.toString());
                        }}
                    }}
                }} catch (e) {{}}
            </script>
            """,
            height=0,
            width=0,
        )
