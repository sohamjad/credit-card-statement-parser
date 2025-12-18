def detect_bank(text: str) -> str:
    t = text.lower()

    if "hdfc bank" in t:
        return "hdfc"
    if "icici bank" in t:
        return "icici"
    if "wells fargo" in t:
        return "wells_fargo"
    if "chase" in t:
        return "chase"
    if "american express" in t:
        return "amex"

    raise ValueError("Unsupported bank")
