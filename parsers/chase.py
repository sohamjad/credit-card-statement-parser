import re
from parsers.base import BaseParser





class ChaseParser(BaseParser):
    def extract(self, text: str) -> dict:
        return {
            "issuer": "Chase",
            "card_last_4": re.search(
                r"\*{4} \*{4} \*{4} (\d{4})", text
            ).group(1),
            "statement_period": None,     # Not present in PDF
            "payment_due_date": None,     # Not present in PDF
            "total_amount_due": re.search(
                r"Ending Balance:\$(\d+[.,]\d+)", text
            ).group(1),
        }
