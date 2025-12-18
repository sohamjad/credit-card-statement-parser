import os
import json

from extractor.text_extractor import extract_text
from utils.bank_detector import detect_bank

from parsers.amex import AmexParser
from parsers.chase import ChaseParser
from parsers.hdfc import HDFCParser
from parsers.wells_fargo import WellsFargoParser
from parsers.icici import ICICIParser


PARSERS = {
    "amex": AmexParser(),
    "chase": ChaseParser(),
    "hdfc": HDFCParser(),
    "wells_fargo": WellsFargoParser(),
    "icici": ICICIParser(),
}


def parse_pdf(pdf_path: str):
    text = extract_text(pdf_path)
    bank = detect_bank(text)
    parser = PARSERS[bank]
    return parser.extract(text)


if __name__ == "__main__":

    pdf_files = [f for f in os.listdir() if f.lower().endswith(".pdf")]

    if not pdf_files:
        print("❌ No PDF files found in this folder.")
        exit()

    for pdf in pdf_files:
        print("\n==============================")
        print("📄 Parsing:", pdf)

        try:
            result = parse_pdf(pdf)
            print(json.dumps(result, indent=4))
        except Exception as e:
            print("❌ Failed to parse:", e)
