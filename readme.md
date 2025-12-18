# Credit Card Statement PDF Parser

## Objective
Parse credit card PDF statements from multiple banks and extract key information in a structured format.

## Supported Banks
- American Express
- Chase
- HDFC Bank
- ICICI Bank
- Wells Fargo

## Extracted Fields
- Issuer
- Card Last 4 Digits
- Statement Period
- Payment Due Date
- Total Amount Due

## Tech Stack
- Python 3
- pdfplumber
- Regex-based text extraction

## How It Works
1. Extracts raw text from PDF using `pdfplumber`
2. Detects bank issuer automatically
3. Uses bank-specific parsers
4. Outputs structured JSON

## How to Run
```bash
pip install -r requirements.txt
python main.py
