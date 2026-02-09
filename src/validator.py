def validate_claim(fields):
    mandatory = ["policyNumber", "policyholderName", "incidentDate", "incidentLocation", "incidentDescription", "claimType"]
    missing = [f for f in mandatory if not fields.get(f)]
    return missing
