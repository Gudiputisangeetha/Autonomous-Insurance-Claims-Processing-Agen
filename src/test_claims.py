from router import route_claim
from validator import validate_claim

# -------------------- Mock test cases --------------------
test_cases = [
    {
        "description": "Minor rear-end collision",
        "estimate": 18000,
        "claimType": "auto"
    },
    {
        "description": "Passenger injured in side collision",
        "estimate": 12000,
        "claimType": "injury"
    },
    {
        "description": "Staged accident, inconsistent reporting",
        "estimate": 5000,
        "claimType": "auto"
    },
    {
        "description": "Rear-end collision with missing estimate",
        "estimate": None,
        "claimType": "auto"
    },
    {
        "description": "Minor fender-bender, no missing fields",
        "estimate": 8000,
        "claimType": "property"
    }
]

# -------------------- Run test cases --------------------
for i, case in enumerate(test_cases, 1):
    print(f"\n----- TEST CASE {i} -----")
    
    # Simulate extracted fields (normally returned by extractor)
    fake_extracted_fields = {
        "policyNumber": "XYZ-98765",
        "policyholderName": "Jane Doe",
        "incidentDate": "2026-02-08",
        "incidentTime": "14:30",
        "incidentLocation": "City Center",
        "incidentDescription": case["description"],
        "claimant": "Jane Doe",
        "thirdParties": None,
        "contactDetails": "555-123-4567",
        "assetType": "vehicle",
        "assetId": "VIN123456789",
        "estimatedDamage": case["estimate"],
        "claimType": case["claimType"],
        "attachments": "photo1.jpg",
        "initialEstimate": case["estimate"]
    }

    # Validate fields
    missing_fields = validate_claim(fake_extracted_fields)

    # Route claim
    route = route_claim(fake_extracted_fields, missing_fields)

    # Print results
    print("Extracted Fields:")
    print(fake_extracted_fields)
    print("Missing Fields:")
    print(missing_fields)
    print("Routing Decision:")
    print(route)
