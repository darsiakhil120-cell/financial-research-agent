
import pymupdf
from pathlib import Path


def extract_pdf_text(pdf_path):
    """
    Extract text from a PDF page by page.
    Preserves page numbers and source filename.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    extracted_pages = []

    with pymupdf.open(pdf_path) as document:

        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()

            if text:
                extracted_pages.append({
                    "source": pdf_path.name,
                    "page": page_number,
                    "text": text
                })

    if not extracted_pages:
        raise ValueError(
            "No text extracted. The PDF may contain scanned images."
        )

    return extracted_pages


if __name__ == "__main__":
    print("PDF loader module is ready.")
