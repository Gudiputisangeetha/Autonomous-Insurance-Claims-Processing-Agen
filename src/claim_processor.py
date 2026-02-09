import json
from pathlib import Path
from extractor import extract_fields, extract_text_from_pdf, save_raw_text
from router import route_claim

OUTPUT_JSON = Path("output/final")
OUTPUT_JSON.mkdir(parents=True, exist_ok=True)

def infer_claim_type(text):
    t = text.lower()
    rules = {
        "Auto": ["accident", "collision", "crash"],
        "Theft": ["stolen", "theft", "burglary"],
        "Fire": ["fire", "burn"],
        "Water": ["flood", "leak"]
    }
    for k, v in rules.items():
        if any(w in t for w in v):
            return k, 0.7
    return None, 0.0

def infer_damage(text):
    import re
    matches = re.findall(r"\$?\s?(\d{1,3}(?:,\d{3})+)", text)
    values = []
    for m in matches:
        try:
            values.append(float(m.replace(",", "")))
        except:
            pass
    return (max(values), 0.7) if values else (None, 0.0)

def process_claim_file(file_path):
    missing_fields = []

    # ---------- STEP 1: READ FILE ----------
    try:
        if file_path.suffix.lower() == ".pdf":
            raw_text = extract_text_from_pdf(file_path)
        else:
            raw_text = file_path.read_text(encoding="utf-8")

        if not raw_text or not raw_text.strip():
            return "Manual Review", ["Unreadable file"]

    except Exception as e:
        return "Manual Review", ["Unreadable file"]

    # ---------- STEP 2: SAVE RAW TEXT ----------
    save_raw_text(file_path.stem, raw_text)

    # ---------- STEP 3: EXTRACT FIELDS ----------
    fields, confidence = extract_fields(raw_text)

    # ---------- STEP 4: CHECK MANDATORY FIELDS ----------
    mandatory_fields = [
        "policyNumber",
        "incidentDate",
        "incidentDescription",
        "claimType",
        "estimatedDamage"
    ]

    for field in mandatory_fields:
        if not fields.get(field):
            missing_fields.append(field)

    # 🚨 IMPORTANT: DO NOT TOUCH "Unreadable file" HERE

    # ---------- STEP 5: ROUTE ----------
    route = route_claim(fields, confidence, missing_fields)

    return route, missing_fields
