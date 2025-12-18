from utils.regex_utils import safe_search
from parsers.base import BaseParser


class WellsFargoParser(BaseParser):
    def extract(self, text: str) -> dict:
        return {
            "issuer": "Wells Fargo",
            "card_last_4": safe_search(r"Ending in\s+(\d{4})", text),
            "statement_period": safe_search(
                r"(\d{2}/\d{2}/\d{4}\s+to\s+\d{2}/\d{2}/\d{4})", text
            ),
            "payment_due_date": safe_search(
                r"Payment Due Date\s+(\d{2}/\d{2}/\d{4})", text
            ),
            "total_amount_due": safe_search(
                r"New Balance\s*\$([\d,]+\.\d+)", text
            ),
        }
