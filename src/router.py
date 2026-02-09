def route_claim(fields, confidence, missing_fields):
    """
    Routes claim strictly according to assessment rules.
    """

    missing_fields = missing_fields or []

    # 🚨 HARD RULE 1: Unreadable or missing mandatory fields → Manual Review
    if "Unreadable file" in missing_fields or len(missing_fields) > 0:
        return "Manual Review"

    # Confidence score
    score = sum(confidence.values()) / max(len(confidence), 1)

    damage = fields.get("estimatedDamage") or 0
    text = (fields.get("incidentDescription") or "").lower()

    # 🚨 HARD RULE 2: Investigation flags
    if (
        "fraud" in text
        or "inconsistent" in text
        or "staged" in text
        or "injury" in text
        or damage >= 50000
    ):
        return "Investigation"

    # Normal routing
    if score >= 0.85:
        return "Fast-track"
    elif score >= 0.6:
        return "Specialist Queue"
    else:
        return "Manual Review"
