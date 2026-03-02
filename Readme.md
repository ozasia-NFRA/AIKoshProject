⸻

NFRA Financial Reporting Compliance – Stage-1 Demo

Purpose

This repository demonstrates a regulator-grade, deterministic compliance engine for NFRA.
It shows an end-to-end flow from real PDF ingestion to explainable compliance outcomes, using explicit, visible rules (80 rules).

Stage-1 focus is correctness, transparency, and auditability, not AI hype.

⸻

What This Demo Does
	1.	Reads a real company annual report PDF
	2.	Extracts unstructured text and tables
	3.	Normalises key financial sections and values
	4.	Applies 80 deterministic compliance rules
	5.	Produces explainable non-compliance results

⸻

Repository Structure

nfra_compliance_demo/
├── run_demo.py                # Entry point (reviewer runs this)
├── pipeline/
│   ├── pdf_reader.py          # Reads PDF (text + tables)
│   └── normaliser.py          # Converts raw extraction → structured data
├── engine/
│   └── compliance_engine.py   # Deterministic rule evaluation
├── rules/
│   └── rules_80_explicit.py   # Explicit list of 80 compliance rules
├── requirements.txt
└── sample_annual_report.pdf  # Can be replaced with any PDF


⸻

How to Run (Reviewer Instructions)

1. Setup

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

2. Choose Input PDF
	•	Use the provided sample_annual_report.pdf, or
	•	Replace it with any real annual report PDF (keep the same filename)

3. Run

python run_demo.py


⸻

What Happens Internally (Execution Flow)
	1.	PDF Ingestion
pipeline/pdf_reader.py
Uses pdfplumber to extract:
	•	page text
	•	tabular data
(works for digital PDFs)
	2.	Normalisation
pipeline/normaliser.py
Converts extracted content into:
	•	detected sections (Balance Sheet, CSR, Notes, etc.)
	•	key financial numbers
	•	full searchable text
	3.	Rule Evaluation
engine/compliance_engine.py
Applies 80 explicit rules from:
	•	rules/rules_80_explicit.py
Rules are:
	•	deterministic
	•	auditable
	•	framework-tagged (Ind AS, Schedule III, Companies Act, SEBI, RBI, ESG)
	4.	Output
Printed to terminal:
	•	rule violated
	•	compliance status
	•	reason (explainable)

⸻

Example Output

{'rule': 'Assets = Liabilities + Equity',
 'status': 'NON_COMPLIANT',
 'reason': '1250 != 1200'}

{'rule': 'CSR spend disclosed',
 'status': 'NON_COMPLIANT',
 'reason': 'CSR discussed without quantitative spend'}


⸻

Design Principles (Important for NFRA)
	•	AI is used upstream (document understanding / extraction)
	•	Compliance decisions are deterministic
	•	No probabilistic or hallucinated outcomes
	•	Every non-compliance is explainable and traceable
	•	Suitable for regulatory review and legal defensibility

⸻

Scope Note (Stage-1)
	•	This demo focuses on the core compliance engine
	•	Advanced UI, analytics dashboards, multilingual chatbots, and agentic workflows are planned for Stage-2

⸻

End of README

⸻