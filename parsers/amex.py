import re


class AmexParser:
    def extract(self, text: str) -> dict:
        result = {
            "issuer": "American Express",
            "card_last_4": None,
            "statement_period": None,
            "payment_due_date": None,
            "total_amount_due": None
        }

        if not text:
            return result

        # -------- CARD LAST 4 / 5 DIGITS --------
        m = re.search(r"XXXX[-\s]XXXXXX[-\s](\d{4,5})", text)
        if m:
            result["card_last_4"] = m.group(1)

        # -------- STATEMENT PERIOD --------
        m = re.search(
            r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}"
            r"\s+to\s+"
            r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},\s+\d{4}",
            text,
            re.IGNORECASE
        )
        if m:
            result["statement_period"] = m.group(0)

        # -------- PAYMENT DUE DATE --------
        m = re.search(r"Due by\s*([A-Za-z]+\s*\d{1,2},\s*\d{4})", text)
        if m:
            result["payment_due_date"] = m.group(1)

        # -------- TOTAL AMOUNT DUE --------
        # Try multiple formats
        patterns = [
            r"Total Amount Due\s*Rs\.?\s*([\d,]+\.\d{2})",
            r"Minimum Payment\s*Rs\.?\s*([\d,]+\.\d{2})",
            r"Minimum Payment:\s*Rs([\d,]+\.\d{2})"
        ]

        for p in patterns:
            m = re.search(p, text)
            if m:
                result["total_amount_due"] = m.group(1)
                break

        return result
