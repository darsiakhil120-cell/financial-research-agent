# Financial Research Agent

An AI-powered financial document analysis application built using Python, LangGraph, Gemini API and Streamlit.

The application extracts financial information from annual reports, calculates financial performance metrics, generates AI-powered research insights and supports human approval before producing the final report.

## Project Overview

Financial annual reports contain large amounts of financial information. Manually reviewing these documents and calculating financial metrics can be time-consuming.

The Financial Research Agent automates part of this process by:

- Extracting financial information from PDF documents.
- Identifying revenue, expenses and profit figures.
- Calculating financial growth rates and profit margins.
- Generating financial research insights using Gemini.
- Managing the analysis process through LangGraph.
- Supporting human review and approval.
- Maintaining source-page references for extracted figures.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| LangGraph | Workflow orchestration |
| Gemini API | AI-powered financial analysis |
| LangChain | LLM integration |
| PyMuPDF | PDF text extraction |
| Pandas | Financial data presentation |
| NumPy | Numerical computing dependency |
| Git and GitHub | Version control |

## System Architecture

```text
             PDF Upload
                  |
                  v
          Streamlit Interface
                  |
                  v
       Document Processing Node
                  |
                  v
       Financial Extraction Node
                  |
                  v
         Financial Calculations
                  |
                  v
       Gemini Research Node
                  |
                  v
          Human Review Node
                  |
           Approval Decision
                  |
                  v
          Final Report Node
                  |
                  v
        Financial Research Report
```

## Project Structure

```text
financial-research-agent/
│
├── data/
│
├── src/
│   ├── data_loader.py
│   ├── financial_tools.py
│   ├── graph_state.py
│   ├── llm.py
│   ├── nodes.py
│   └── workflow.py
│
├── app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Key Features

### 1. PDF Document Processing

Uses PyMuPDF to extract text from PDF pages while preserving document names and physical page numbers.

### 2. Financial Data Extraction

Uses Python and regular expressions to extract:

- Revenue from operations
- Total expenses
- Profit for the year

### 3. Financial Calculations

Calculates:

- Revenue growth
- Profit growth
- Expense growth
- Profit margin for both financial years

Growth rate:

```python
((current_value - previous_value) / abs(previous_value)) * 100
```

Profit margin:

```python
(profit / revenue) * 100
```

### 4. AI-Powered Financial Research

Gemini analyzes the extracted financial figures and calculated metrics to generate structured insights covering revenue performance, expenses, profitability, observations and potential financial concerns.

### 5. LangGraph Workflow

The application uses specialized workflow nodes and shared state to organize the analysis process.

The workflow includes:

- Document processing
- Financial extraction
- Financial research
- Human review
- Final report generation

### 6. Human-in-the-Loop

Uses LangGraph's `interrupt()` mechanism to pause the workflow and wait for human approval before generating the final report.

### 7. Source References

Maintains the source PDF filename and physical PDF page number for each extracted financial metric.

### 8. Financial Dashboard

The Streamlit interface provides:

- PDF upload
- Financial KPI cards
- Financial comparison charts
- Gemini research insights
- Source references
- Human approval
- Downloadable research report

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/darsiakhil120-cell/financial-research-agent.git
```

### 2. Navigate to the project

```bash
cd financial-research-agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never commit your actual API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## Example Financial Analysis

The application was tested using the Infosys Integrated Annual Report 2024–25.

All monetary values are in INR crore.

| Financial Metric | FY 2025 | FY 2024 |
|---|---:|---:|
| Revenue | 162,990 | 153,670 |
| Total Expenses | 128,982 | 122,393 |
| Profit for the Year | 26,750 | 26,248 |

Calculated metrics:

| Metric | Result |
|---|---:|
| Revenue Growth | 6.06% |
| Profit Growth | 1.91% |
| Expense Growth | 5.38% |
| Profit Margin (2025) | 16.41% |
| Profit Margin (2024) | 17.08% |

## Current Limitations

- The current financial statement extraction uses fixed PDF pages 276–277 from the Infosys annual report.
- Financial statement page detection for different companies and report formats is not yet implemented.
- The current extraction logic supports the specific statement layout used in the Infosys test document.
- Scanned PDFs requiring OCR are not currently supported.
- Financial extraction currently focuses on revenue, total expenses and profit for the year.

## Future Improvements

- Automatic financial statement page detection.
- Support for annual reports from multiple companies.
- OCR support for scanned documents.
- Extraction of balance sheet and cash flow information.
- More comprehensive financial ratios.
- Automated financial data validation.
- Improved evaluation and testing of extracted financial figures.

## Author

**Darsi Akhil**

B.Tech – Artificial Intelligence and Data Science

GitHub: https://github.com/darsiakhil120-cell

---

*Built as a practical project to explore AI-powered financial document analysis, LLM integration and LangGraph workflow orchestration.*