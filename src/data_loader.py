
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

def find_financial_pages(extracted_pages):
    keywords = [
        "revenue",
        "expenses",
        "profit and loss",
        "balance sheet",
        "total assets",
        "total liabilities",
        "cash flow",
        "financial statements"
    ]

    results = []

    for page in extracted_pages:
        text = page["text"].lower()

        matched_keywords = [
            keyword for keyword in keywords
            if keyword in text
        ]

        if matched_keywords:
            results.append({
                "source": page["source"],
                "page": page["page"],
                "keywords": matched_keywords
            })
def extract_statement_pages(pdf_path, page_numbers):
    """
    Extract selected PDF pages for financial statement analysis.
    Page numbers are 1-based.
    """
    import pymupdf
    from pathlib import Path

    pdf_path = Path(pdf_path)
    extracted = []

    with pymupdf.open(pdf_path) as document:
        for page_number in page_numbers:
            if page_number < 1 or page_number > len(document):
                continue

            page = document[page_number - 1]

            extracted.append({
                "source": pdf_path.name,
                "page": page_number,
                "text": page.get_text("text").strip()
            })

    return extracted
    return results




if __name__ == "__main__":
    print("PDF loader module is ready.")
