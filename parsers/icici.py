from utils.regex_utils import safe_search
from parsers.base import BaseParser


class ICICIParser(BaseParser):
    def extract(self, text: str) -> dict:
        return {
            "issuer": "ICICI Bank",
            "card_last_4": safe_search(r"X{4}(\d{4})", text),
            "statement_period": safe_search(
                r"Statement Period\s*[:\-]\s*(.*)", text
            ),
            "payment_due_date": safe_search(
                r"Payment Due Date\s*[:\-]?\s*([A-Za-z]+\s+\d{1,2},\s+\d{4})",
                text,
            ),
            "total_amount_due": safe_search(
                r"Total Amount Due\s*₹?\s*([\d,]+\.\d+)", text
            ),
        }
