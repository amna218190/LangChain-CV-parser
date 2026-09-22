import os
from pathlib import Path
from pypdf import PdfReader


def parse_cv_pdf(file_path: str) -> str:
    """Reads a PDF resume and extracts plain text across all pages."""
    pdf_path = Path(file_path)

    if not pdf_path.is_file():
        raise FileNotFoundError(f"CV file not found: {file_path}")

    reader = PdfReader(pdf_path)
    extracted_text = []

    for page_idx, page in enumerate(reader.pages):
        page_text = page.extract_text()
        if page_text:
            extracted_text.append(page_text.strip())

    return "\n\n".join(extracted_text)


def export_to_txt(text_content: str, output_path: str) -> None:
    """Saves extracted text to a .txt or .md file."""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text_content)


if __name__ == "__main__":
    test_pdf = os.path.join("cvs", "sample_cv.pdf")

    if os.path.exists(test_pdf):
        print(f"Parsing: {test_pdf} ...")
        text = parse_cv_pdf(test_pdf)
        print(f"Extracted {len(text)} characters successfully.\n")

        # Preview output
        print("--- Text Preview (first 250 characters) ---")
        print(text[:250])
    else:
        print(f"Add a PDF file at '{test_pdf}' to run this test.")