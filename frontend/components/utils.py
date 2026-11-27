"""
HTML sanitization helper for Streamlit st.markdown(..., unsafe_allow_html=True).
Strips leading indentation from every line so Markdown never treats indented HTML as a code block.
"""


def clean_html(raw_html: str) -> str:
    """Strip leading whitespace from each line and drop blank lines."""
    return "\n".join(line.strip() for line in raw_html.splitlines() if line.strip())
