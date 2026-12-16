import html, re

def clean_text(text: str) -> str:
    # Strip HTML entities
    text = html.unescape(text)
    # Lowercase
    text = text.lower()
    # Collapse whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text