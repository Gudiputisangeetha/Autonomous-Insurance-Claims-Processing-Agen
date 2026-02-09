import os
from extractor import extract_fields
from validator import validate_claim
from router import route_claim

# -------------------- Paths --------------------
RAW_TEXT_DIR = "output/raw_text/"  # folder with your FNOL text files

# -------------------- Find all .txt files --------------------
fnol_files = [
    os.path.join(RAW_TEXT_DIR, f)
    for f in os.listdir(RAW_TEXT_DIR)
    if f.lower().endswith(".txt")
]

if not fnol_files:
    print("No FNOL text files found in", RAW_TEXT_DIR)
    exit()

# -------------------- Process each FNOL file --------------------
for i, file_path in enumerate(fnol_files, 1):
    print(f"\n===== FNOL FILE {i}: {os.path.basename(file_path)} =====")

    # Extract fields
    extracted_fields = extract_fields(file_path)

    # Validate missing / inconsistent fields
    missing_fields = validate_claim(extracted_fields)

    # Route claim
    route = route_claim(extracted_fields, missing_fields)

    # Display results
    print("Extracted Fields:")
    print(extracted_fields)
    print("\nMissing / Invalid Fields:")
    print(missing_fields)
    print("\nRouting Decision:")
    print(route)
