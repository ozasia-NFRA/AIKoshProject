import pdfplumber
import logging

logger = logging.getLogger(__name__)


def read_pdf(pdf_path):
    text = ""
    tables = []

    logger.info("Opening PDF file")

    with pdfplumber.open(pdf_path) as pdf:
        logger.info(f"Total pages detected: {len(pdf.pages)}")

        for i, page in enumerate(pdf.pages):
            page_text = page.extract_text()
            if page_text:
                text += "\n" + page_text
            logger.debug(f"Processed page {i+1}")

            page_tables = page.extract_tables()
            if page_tables:
                tables.extend(page_tables)

    logger.info("PDF extraction complete")

    return {
        "raw_text": text,
        "tables": tables
    }