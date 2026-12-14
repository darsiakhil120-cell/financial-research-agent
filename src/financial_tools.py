import re
def calculate_growth(current, previous):
    if previous == 0:
        return None

    return round(((current - previous) / abs(previous)) * 100, 2)


def calculate_profit_margin(profit, revenue):
    if revenue == 0:
        return None

    return round((profit / revenue) * 100, 2)


def analyze_financials(financial_data):
    revenue_2025 = financial_data["revenue_2025"]
    revenue_2024 = financial_data["revenue_2024"]

    profit_2025 = financial_data["profit_2025"]
    profit_2024 = financial_data["profit_2024"]

    expenses_2025 = financial_data["expenses_2025"]
    expenses_2024 = financial_data["expenses_2024"]

    return {
        "revenue_growth": calculate_growth(
            revenue_2025, revenue_2024
        ),
        "profit_growth": calculate_growth(
            profit_2025, profit_2024
        ),
        "expense_growth": calculate_growth(
            expenses_2025, expenses_2024
        ),
        "profit_margin_2025": calculate_profit_margin(
            profit_2025, revenue_2025
        ),
        "profit_margin_2024": calculate_profit_margin(
            profit_2024, revenue_2024
        )
    }



def extract_profit_loss_data(statement_pages):

    patterns = {
        "revenue": r"Revenue from operations\s+[\d.]+\s+([\d,]+)\s+([\d,]+)",
        "expenses": r"Total expenses\s+([\d,]+)\s+([\d,]+)",
        "profit": r"Profit for the year\s+([\d,]+)\s+([\d,]+)"
    }

    financial_data = {}
    source_references = {}

    for metric, pattern in patterns.items():

        match_found = False

        for page in statement_pages:
            match = re.search(
                pattern,
                page["text"],
                re.IGNORECASE
            )

            if match:
                financial_data[f"{metric}_2025"] = int(
                    match.group(1).replace(",", "")
                )

                financial_data[f"{metric}_2024"] = int(
                    match.group(2).replace(",", "")
                )

                source_references[metric] = {
                    "source": page["source"],
                    "pdf_page": page["page"],
                    "values_for": ["2025", "2024"]
                }

                match_found = True
                break

        if not match_found:
            raise ValueError(
                f"Could not extract {metric} from supplied pages"
            )

    financial_data["source_references"] = source_references

    return financial_data
def generate_financial_analysis(statement_pages):
    financial_data = extract_profit_loss_data(statement_pages)

    analysis = analyze_financials(financial_data)

    return {
        "financial_data": financial_data,
        "analysis": analysis
    }