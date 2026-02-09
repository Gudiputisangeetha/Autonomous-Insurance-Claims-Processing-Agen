🧾 Autonomous Insurance Claims Processing Agent
1. Problem Statement

This project implements a lightweight autonomous agent that processes FNOL (First Notice of Loss) documents.

The agent:

Extracts key structured fields from FNOL PDF and TXT documents

Identifies missing or inconsistent mandatory fields

Classifies and routes claims to the correct workflow

Provides a clear routing decision per claim

The solution is designed to be simple, auditable, and compliant with the assessment rules.

2. Sample FNOL Documents

The system processes 3–5 dummy FNOL documents provided in:

PDF format

TXT format

Documents are expected to be placed in the data/ directory.

Unreadable or malformed files are safely handled and routed for manual review.

3. Fields Extracted
Policy Information

Policy Number

Policyholder Name

Effective Dates

Incident Information

Incident Date

Incident Time

Incident Location

Incident Description

Involved Parties

Claimant

Third Parties

Contact Details

Asset Details

Asset Type

Asset ID

Estimated Damage

Other Mandatory Fields

Claim Type

Attachments

Initial Estimate

If any mandatory field cannot be extracted, it is reported as missing.

4. Routing Rules (Strictly Followed)

Routing decisions are made according to the assessment rules:

Fast-track

Estimated damage < 25,000

No mandatory fields missing

Manual Review

Any mandatory field is missing

FNOL file is unreadable or invalid

Investigation

Incident description contains keywords such as:

fraud

inconsistent

staged

Specialist Queue

Claim type involves injury

Unreadable FNOL files are always routed to Manual Review, as required.

5. Output Format (JSON)

Each processed FNOL produces a structured output in the following format:

{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "",
  "reasoning": ""
}

6. Tools & Frameworks Used

Python 3.9+

pdfplumber – PDF text extraction

PyPDF2 – PDF validation and fallback handling

rapidfuzz – Fuzzy keyword matching to handle format variations

pathlib – File system handling

Fuzzy matching is used only to improve robustness and does not override mandatory field checks.

7. Installation

Ensure Python 3.9 or higher is installed.

Install dependencies:

pip install pdfplumber PyPDF2 rapidfuzz


On Windows:

py -m pip install pdfplumber PyPDF2 rapidfuzz

8. How to Run

Place FNOL PDF/TXT files in the data/ directory.

Run the processing script:

py src/process_all_claims.py


Outputs:

Extracted raw text → output/raw_text/

Structured JSON results → output/final/

Summary routing log printed to console

9. Project Structure
claims-agent/
│
├── data/                  # Input FNOL PDF/TXT files
├── src/
│   ├── extractor.py       # Field extraction logic
│   ├── router.py          # Routing rules
│   ├── claim_processor.py # End-to-end claim handling
│   └── process_all_claims.py
│
├── output/
│   ├── raw_text/
│   └── final/
│
└── README.md

10. Notes on Design Decisions

The system prioritizes correct routing over aggressive automation

All routing decisions are explainable and auditable

Smart inference is used conservatively and never bypasses mandatory checks

The solution is intentionally lightweight and easy to review