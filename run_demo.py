import logging

from pipeline.pdf_reader import read_pdf
from pipeline.normaliser import normalise
from rules.rules_80_explicit import NFRA_RULES
from engine.compliance_engine import evaluate


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    pdf_path = "sample_annual_report.pdf"

    logger.info("Starting NFRA compliance pipeline")
    logger.info(f"Reading PDF: {pdf_path}")

    raw = read_pdf(pdf_path)

    logger.info(f"Extracted text length: {len(raw['raw_text'])} characters")
    logger.info(f"Extracted tables count: {len(raw['tables'])}")

    document = normalise(raw)

    logger.info(f"Extracted numbers: {document['numbers']}")

    results = evaluate(document, NFRA_RULES)

    compliant = sum(1 for r in results if r["status"] == "COMPLIANT")
    non_compliant = sum(1 for r in results if r["status"] == "NON_COMPLIANT")
    insufficient = sum(1 for r in results if r["status"] == "INSUFFICIENT_DATA")

    logger.info("Rule evaluation complete")
    logger.info(f"COMPLIANT: {compliant}")
    logger.info(f"NON_COMPLIANT: {non_compliant}")
    logger.info(f"INSUFFICIENT_DATA: {insufficient}")

    print("\n--- DETAILED RESULTS ---\n")
    for r in results:
        print(r)


if __name__ == "__main__":
    main()