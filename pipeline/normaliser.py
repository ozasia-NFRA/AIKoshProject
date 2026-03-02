import re


def extract_number(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    if match:
        try:
            return float(match.group(1).replace(",", ""))
        except:
            return None
    return None


def normalise(raw):
    text = raw["raw_text"]

    numbers = {
        "Total Assets": extract_number(r"Total Assets\s+([\d,\.]+)", text),
        "Total Liabilities": extract_number(r"Total Liabilities\s+([\d,\.]+)", text),
        "Equity": extract_number(r"Equity\s+([\d,\.]+)", text),
    }

    document = {
        "text": text,
        "numbers": numbers
    }

    return document