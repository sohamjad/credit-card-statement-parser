class BaseParser:
    def extract(self, text: str) -> dict:
        raise NotImplementedError("Each bank parser must implement extract()")
