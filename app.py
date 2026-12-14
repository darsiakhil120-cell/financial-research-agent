
import streamlit as st
import os
import json
import html
from pathlib import Path
import pandas as pd

from src.workflow import (
    run_initial_analysis,
    resume_after_review
)


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Financial Research Agent",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. DARK THEME CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F8FAFC;
}

[data-testid="stHeader"] {
    background-color: #0B1120;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #334155;
}

section[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #F8FAFC;
}

.subtitle {
    color: #94A3B8;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #60A5FA;
    margin-top: 20px;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

/* PDF uploader */

[data-testid="stFileUploader"] {
    background-color: #172338 !important;
    border: 1px dashed #3B82F6 !important;
    border-radius: 12px;
    padding: 15px;
}

[data-testid="stFileUploader"] section {
    background-color: #172338 !important;
    border: none !important;
}

[data-testid="stFileUploader"] button {
    background-color: #2563EB !important;
    color: white !important;
}

/* Financial metric cards */

div[data-testid="stMetric"] {
    background-color: #111827 !important;
    border: 1px solid #334155 !important;
    padding: 20px;
    border-radius: 12px;
}

div[data-testid="stMetric"] label {
    color: #94A3B8 !important;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #F8FAFC !important;
}

div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #34D399 !important;
}

/* Buttons */

.stButton button {
    background-color: #2563EB !important;
    color: white !important;
    border-radius: 8px;
    border: none;
    font-weight: 600;
    padding: 10px 18px;
}

.stButton button:hover {
    background-color: #1D4ED8 !important;
}

/* Custom dark data panels */

.dark-panel {
    background-color: #111827;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 18px;
    color: #E2E8F0;
    margin-bottom: 18px;
    overflow-x: auto;
}

.dark-panel pre {
    background-color: transparent;
    color: #E2E8F0;
    white-space: pre-wrap;
    font-family: Consolas, monospace;
    font-size: 14px;
    margin: 0;
}

/* Feature cards */

.feature-card {
    background: #172554;
    border: 1px solid #3B82F6;
    border-radius: 12px;
    padding: 22px 12px;
    text-align: center;
    color: #F8FAFC;
    font-size: 15px;
    font-weight: 600;
    min-height: 75px;
}

/* Custom messages */

.custom-message {
    background: #172554;
    border: 1px solid #3B82F6;
    border-radius: 10px;
    padding: 16px;
    color: #F8FAFC;
    margin-bottom: 15px;
}

.custom-success {
    background: #064E3B;
    border: 1px solid #10B981;
    border-radius: 10px;
    padding: 12px;
    color: #D1FAE5;
    margin-bottom: 15px;
}

.custom-error {
    background: #450A0A;
    border: 1px solid #EF4444;
    border-radius: 10px;
    padding: 12px;
    color: #FEE2E2;
    margin-bottom: 15px;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. HELPER FUNCTIONS
# ==================================================

def format_insights(insights):

    if isinstance(insights, list):
        return "\n".join(
            item.get("text", "")
            for item in insights
            if isinstance(item, dict)
        )

    if isinstance(insights, str):
        return insights

    return str(insights)


def show_dark_panel(data):

    formatted_data = json.dumps(
        data,
        indent=4,
        ensure_ascii=False
    )

    safe_data = html.escape(formatted_data)

    st.markdown(
        f'<div class="dark-panel"><pre>{safe_data}</pre></div>',
        unsafe_allow_html=True
    )


# ==================================================
# 4. SIDEBAR
# ==================================================

st.sidebar.title("📊 Financial Research")

st.sidebar.caption(
    "AI-powered financial document intelligence"
)

st.sidebar.markdown("---")

st.sidebar.subheader("Document Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload Annual Report",
    type=["pdf"],
    help="Upload a financial annual report in PDF format."
)

if uploaded_file:

    st.sidebar.markdown(
        '<div class="custom-success">'
        'PDF uploaded successfully!'
        '</div>',
        unsafe_allow_html=True
    )

    st.sidebar.write("**File:**", uploaded_file.name)

    st.sidebar.write(
        "**Size:**",
        f"{uploaded_file.size / (1024 * 1024):.2f} MB"
    )

st.sidebar.markdown("---")

st.sidebar.caption(
    "Powered by Python, LangGraph and Gemini AI"
)


# ==================================================
# 5. MAIN DASHBOARD HEADER
# ==================================================

st.markdown(
    '<div class="main-title">Financial Research Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered financial intelligence and document analysis'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("---")

st.markdown(
    '<div class="section-title">Document Intelligence</div>',
    unsafe_allow_html=True
)

st.write(
    "Transform financial reports into structured research "
    "with automated extraction, financial calculations "
    "and AI-powered insights."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        '<div class="feature-card">'
        '📄 PDF Document Analysis</div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        '<div class="feature-card">'
        '📊 Financial Performance Metrics</div>',
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        '<div class="feature-card">'
        '🤖 AI-Powered Research</div>',
        unsafe_allow_html=True
    )


# ==================================================
# 6. START FINANCIAL ANALYSIS
# ==================================================

if uploaded_file:

    st.markdown("---")

    st.markdown(
        '<div class="section-title">Ready to Analyze</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Your financial report is ready for processing."
    )

    if st.button(
        "Start Financial Analysis",
        type="primary",
        use_container_width=True
    ):

        os.makedirs("data", exist_ok=True)

        safe_filename = Path(uploaded_file.name).name
        pdf_path = Path("data") / safe_filename

        try:

            with open(pdf_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

            with st.spinner(
                "Processing document and generating financial insights..."
            ):

                workflow_app, config, result = run_initial_analysis(
                    str(pdf_path)
                )

            st.session_state["workflow_app"] = workflow_app
            st.session_state["workflow_config"] = config
            st.session_state["analysis_result"] = result

            st.rerun()

        except Exception as error:

            st.markdown(
                f'<div class="custom-error">'
                f'Analysis failed: {html.escape(str(error))}'
                f'</div>',
                unsafe_allow_html=True
            )


# ==================================================
# 7. HUMAN REVIEW
# ==================================================

if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]

    if result.get("__interrupt__"):

        interrupt_data = result["__interrupt__"][0].value

        st.markdown("---")

        st.header("Financial Analysis Review")

        st.markdown(
            '<div class="custom-message">'
            'Review the extracted financial figures and '
            'AI-generated insights before approving the report.'
            '</div>',
            unsafe_allow_html=True
        )

        st.subheader("Extracted Financial Data")

        financial_data = interrupt_data["financial_data"]

        show_dark_panel({
            key: value
            for key, value in financial_data.items()
            if key != "source_references"
        })

        st.subheader("Financial Metrics")

        show_dark_panel(interrupt_data["analysis"])

        st.subheader("Source References")

        for metric, reference in financial_data[
            "source_references"
        ].items():

            st.markdown(
                f'<div class="dark-panel">'
                f'<strong>{html.escape(metric.title())}</strong><br>'
                f'Source: {html.escape(reference["source"])}<br>'
                f'PDF Page: {reference["pdf_page"]}'
                f'</div>',
                unsafe_allow_html=True
            )

        st.subheader("Gemini Research Insights")

        insights = format_insights(
            interrupt_data["ai_insights"]
        )

        st.markdown(insights)

        st.markdown("---")

        if st.button(
            "Approve Analysis and Generate Report",
            type="primary",
            use_container_width=True
        ):

            try:

                with st.spinner("Generating final report..."):

                    final_result = resume_after_review(
                        st.session_state["workflow_app"],
                        st.session_state["workflow_config"],
                        approved=True
                    )

                st.session_state["final_report"] = (
                    final_result["final_report"]
                )

                st.rerun()

            except Exception as error:

                st.markdown(
                    f'<div class="custom-error">'
                    f'Approval failed: {html.escape(str(error))}'
                    f'</div>',
                    unsafe_allow_html=True
                )


# ==================================================
# 8. FINAL FINANCIAL REPORT
# ==================================================

if "final_report" in st.session_state:

    report = st.session_state["final_report"]

    st.markdown("---")

    st.header("📈 Financial Research Report")

    financial_data = report["financial_data"]
    metrics = report["financial_metrics"]

    st.caption(
        f"Source document: {report['source']}"
    )

    st.markdown("### Financial Performance")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Revenue (FY 2025)",
            f"₹{financial_data['revenue_2025']:,} Cr",
            f"{metrics['revenue_growth']}%"
        )

    with col2:

        st.metric(
            "Profit (FY 2025)",
            f"₹{financial_data['profit_2025']:,} Cr",
            f"{metrics['profit_growth']}%"
        )

    with col3:

        st.metric(
            "Total Expenses (FY 2025)",
            f"₹{financial_data['expenses_2025']:,} Cr",
            f"{metrics['expense_growth']}%"
        )

    st.markdown("### Profitability")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Profit Margin (2025)",
            f"{metrics['profit_margin_2025']}%"
        )

    with col2:

        st.metric(
            "Profit Margin (2024)",
            f"{metrics['profit_margin_2024']}%"
        )

    # Financial comparison chart

    st.markdown("### Financial Figures Comparison")

    chart_data = pd.DataFrame(
        {
            "FY 2024": [
                financial_data["revenue_2024"],
                financial_data["expenses_2024"],
                financial_data["profit_2024"]
            ],
            "FY 2025": [
                financial_data["revenue_2025"],
                financial_data["expenses_2025"],
                financial_data["profit_2025"]
            ]
        },
        index=["Revenue", "Expenses", "Profit"]
    )

    st.bar_chart(chart_data)

    # Source references

    st.markdown("### Source References")

    for metric, reference in report["source_references"].items():

        st.markdown(
            f'<div class="dark-panel">'
            f'<strong>{html.escape(metric.title())}</strong><br>'
            f'Source: {html.escape(reference["source"])}<br>'
            f'PDF Page: {reference["pdf_page"]}'
            f'</div>',
            unsafe_allow_html=True
        )

    # Gemini research

    st.markdown("### Gemini Research Insights")

    insights = format_insights(report["ai_insights"])

    st.markdown(insights)

    st.markdown(
        '<div class="custom-success">'
        'Human-approved financial research report'
        '</div>',
        unsafe_allow_html=True
    )

    # Download report

    report_text = f"""
FINANCIAL RESEARCH REPORT

Source: {report['source']}

FINANCIAL DATA:
{financial_data}

FINANCIAL METRICS:
{metrics}

SOURCE REFERENCES:
{report['source_references']}

GEMINI RESEARCH INSIGHTS:
{insights}

Review Status: {report['review_status']}
"""

    st.download_button(
        label="Download Financial Research Report",
        data=report_text,
        file_name="financial_research_report.txt",
        mime="text/plain",
        use_container_width=True
    )
