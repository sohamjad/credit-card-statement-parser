from parsers.base import BaseParser
from utils.regex_utils import safe_search
from utils.line_utils import find_value_after_label


class HDFCParser(BaseParser):
    def extract(self, text: str) -> dict:
        lines = [l.strip() for l in text.splitlines() if l.strip()]

        return {
            "issuer": "HDFC Bank",

            "card_last_4": safe_search(r"XXXX\s+XXXX\s+(\d{4})", text),

            "statement_period": safe_search(
                r"Statement Date\s*[:\-]?\s*(\d{2}/\d{2}/\d{4})", text
            ),

            # 🔥 FIXED
            "payment_due_date": find_value_after_label(
                lines,
                ["payment", "due", "date"],
                r"(\d{2}/\d{2}/\d{4})"
            ),

            # 🔥 FIXED
            "total_amount_due": find_value_after_label(
                lines,
                ["total", "dues"],
                r"([\d,]+\.\d{2})"
            ),
        }
