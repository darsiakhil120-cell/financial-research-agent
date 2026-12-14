from typing import TypedDict, Any


class FinancialResearchState(TypedDict):
    pdf_path: str
    source_name: str
    extracted_pages: list
    financial_data: dict
    analysis: dict
    ai_insights: str
    review_status: str
    final_report: dict
    errors: list