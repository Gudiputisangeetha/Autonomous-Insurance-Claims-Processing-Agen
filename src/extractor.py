import re
import json
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

from rapidfuzz import fuzz

# ---------------- CONFIG ---------------- #

OUTPUT_RAW = Path("output/raw_text")
OUTPUT_RAW.mkdir(parents=True, exist_ok=True)

DEBUG_LOG = Path("output/final/summary.log")
DEBUG_LOG.parent.mkdir(parents=True, exist_ok=True)

FIELD_CONFIG = {
    "policyNumber": {
        "keywords": ["policy number", "policy no", "policy #"],
        "threshold": 80
    },
    "incidentDate": {
        "keywords": ["date of loss", "incident date", "loss date"],
        "threshold": 75
    },
    "incidentDescription": {
        "keywords": [
            "incident description",
            "loss description",
            "accident details",
            "description of loss",
            "what happened"
        ],
        "threshold": 65
    },
    "claimType": {
        "keywords": [
            "claim type",
            "type of claim",
            "loss type",
            "claim category"
        ],
        "threshold": 60
    },
    "estimatedDamage": {
        "keywords": [
            "estimated damage",
            "estimated loss",
            "total damage",
            "approximate cost"
        ],
        "threshold": 65
    }
}

# ---------------- UTILITIES ---------------- #

def log_debug(msg):
    with open(DEBUG_LOG, "a", encoding="utf-8") as f:
        f.write(msg + "\n")

def extract_text_from_pdf(path):
    if not pdfplumber:
        raise RuntimeError("pdfplumber not installed")

    try:
        with pdfplumber.open(path) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
            return text.strip()
    except Exception as e:
        log_debug(f"[DEBUG] PDF read failed: {path.name} | {e}")
        raise RuntimeError(str(e))

def save_raw_text(text, source_name):
    out = OUTPUT_RAW / f"{Path(source_name).stem}.txt"
    out.write_text(text, encoding="utf-8")
    print(f"Saved raw text → {out}")

# ---------------- EXTRACTION CORE ---------------- #

def extract_multiline_value(lines, start_idx):
    collected = []
    for i in range(start_idx + 1, len(lines)):
        line = lines[i].strip()
        if not line:
            break
        collected.append(line)
    return " ".join(collected).strip()

def parse_numeric(value):
    if not value:
        return None
    try:
        return float(re.sub(r"[^\d.]", "", value))
    except:
        return None

def extract_fields(text):
    fields = {}
    confidence = {}
    lines = [l.strip() for l in text.splitlines() if l.strip()]

    for field, cfg in FIELD_CONFIG.items():
        best_score = 0
        best_value = None

        for idx, line in enumerate(lines):
            for kw in cfg["keywords"]:
                score = fuzz.partial_ratio(kw.lower(), line.lower())
                if score >= cfg["threshold"] and score > best_score:
                    value = extract_multiline_value(lines, idx)
                    best_score = score
                    best_value = value

        if best_value:
            if field == "estimatedDamage":
                parsed = parse_numeric(best_value)
                if parsed is not None:
                    fields[field] = parsed
                    confidence[field] = 0.9
                else:
                    confidence[field] = 0.0
            else:
                fields[field] = best_value
                confidence[field] = 0.9
        else:
            confidence[field] = 0.0
            log_debug(f"[DEBUG] Could not extract '{field}' via labels.")

    return fields, confidence
