from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command
from src.graph_state import FinancialResearchState
from src.nodes import (
    document_processing_node,
    financial_extraction_node,
    financial_research_node,
    human_review_node,
    final_report_node
)


def route_after_review(state):
    if state["review_status"] == "approved":
        return "approved"

    return "rejected"


def build_workflow():

    graph = StateGraph(FinancialResearchState)

    # Register workflow nodes
    graph.add_node("document_processing", document_processing_node)
    graph.add_node("financial_extraction", financial_extraction_node)
    graph.add_node("financial_research", financial_research_node)
    graph.add_node("human_review", human_review_node)
    graph.add_node("final_report", final_report_node)

    # Connect workflow nodes
    graph.add_edge(START, "document_processing")
    graph.add_edge("document_processing", "financial_extraction")
    graph.add_edge("financial_extraction", "financial_research")
    graph.add_edge("financial_research", "human_review")

    # Route based on human approval
    graph.add_conditional_edges(
        "human_review",
        route_after_review,
        {
            "approved": "final_report",
            "rejected": END
        }
    )

    graph.add_edge("final_report", END)

    checkpointer = MemorySaver()

    return graph.compile(checkpointer=checkpointer)
def run_initial_analysis(pdf_path):
    app = build_workflow()

    initial_state = {
        "pdf_path": pdf_path,
        "source_name": "",
        "extracted_pages": [],
        "financial_data": {},
        "analysis": {},
        "ai_insights": "",
        "review_status": "",
        "final_report": {},
        "errors": []
    }

    config = {
        "configurable": {
            "thread_id": "infosys-analysis-001"
        }
    }

    result = app.invoke(initial_state, config=config)
    snapshot = app.get_state(config)

    print("Workflow next steps:", snapshot.next)
    print("Workflow paused:", bool(snapshot.next))

    return app, config, result
def resume_after_review(app, config, approved=True):
    result = app.invoke(
        Command(resume={"approved": approved}),
        config=config
    )

    return result