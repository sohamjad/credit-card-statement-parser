import re

def safe_search(pattern: str, text: str):
    """
    Safe regex search.
    Returns matched group or None.
    NEVER crashes.
    """
    if not text:
        return None

    match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
    if match:
        return match.group(1)

    return None
