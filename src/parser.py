import pdfplumber
from pathlib import Path

DATA_DIR = Path("data")
RAW_TEXT_DIR = Path("output/raw_text")

RAW_TEXT_DIR.mkdir(parents=True, exist_ok=True)

def extract_text_from_pdf(pdf_path: Path) -> str:
    full_text = []

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text() or ""
            full_text.append(f"\n--- Page {i} ---\n")
            full_text.append(page_text)

    return "\n".join(full_text)


def save_raw_text(pdf_path: Path, text: str):
    txt_filename = pdf_path.stem + ".txt"
    txt_path = RAW_TEXT_DIR / txt_filename

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Saved raw text → {txt_path}")


if __name__ == "__main__":
    for pdf_file in DATA_DIR.glob("*.pdf"):
        print(f"\nProcessing {pdf_file.name}")

        try:
            extracted_text = extract_text_from_pdf(pdf_file)
            save_raw_text(pdf_file, extracted_text)

        except Exception as e:
            print(f"⚠️ Skipping {pdf_file.name}")
            print(f"Reason: {e}")
