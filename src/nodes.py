from src.data_loader import extract_statement_pages


def document_processing_node(state):
    pdf_path = state["pdf_path"]

    pages = extract_statement_pages(
        pdf_path,
        [276, 277]
    )

    return {
        "source_name": pdf_path.split("/")[-1],
        "extracted_pages": pages,
        "errors": []
    }
from src.financial_tools import generate_financial_analysis


def financial_extraction_node(state):
    pages = state["extracted_pages"]

    result = generate_financial_analysis(pages)

    return {
        "financial_data": result["financial_data"],
        "analysis": result["analysis"]
    }
from src.llm import llm


def financial_research_node(state):
    financial_data = state["financial_data"]
    analysis = state["analysis"]
    source = state["source_name"]

    prompt = f"""
    You are a professional financial research analyst.

    Analyze the following financial information extracted
    from {source}.

    All monetary values are in INR crore.

    Financial Data:
    {financial_data}

    Calculated Metrics:
    {analysis}

    Prepare a structured financial analysis covering:

    1. Revenue performance
    2. Expense trends
    3. Profitability
    4. Important observations
    5. Potential financial concerns

    Rules:
    - Use only the supplied financial data.
    - Do not invent figures or facts.
    - Clearly distinguish observations from assumptions.
    - Mention the source document and PDF pages 276-277.
    - Keep the analysis professional and concise.
    """

    response = llm.invoke(prompt)

    return {
        "ai_insights": response.content
    }
from langgraph.types import interrupt


def human_review_node(state):
    review_decision = interrupt({
        "message": "Please review the financial research analysis.",
        "financial_data": state["financial_data"],
        "analysis": state["analysis"],
        "ai_insights": state["ai_insights"]
    })

    if review_decision.get("approved") is True:
        status = "approved"
    else:
        status = "rejected"

    return {
        "review_status": status
    }
def final_report_node(state):
    report = {
        "source": state["source_name"],
        "financial_data": state["financial_data"],
        "source_references": state["financial_data"]["source_references"],
        "financial_metrics": state["analysis"],
        "ai_insights": state["ai_insights"],
        "review_status": state["review_status"]
    }

    return {
        "final_report": report
    }