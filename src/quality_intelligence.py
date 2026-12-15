# Transforms SQL data quality findings into prioritized business insights and recommmended actions.

import json
from pathlib import Path

# Define project and report file locations.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORT_PATH = PROJECT_ROOT / "data" / "northstar_quality_report.json"

def load_sql_report():
    """Load and return the SQL data quality report."""
    with REPORT_PATH.open("r", encoding="utf-8") as report_file:
        return json.load(report_file)


# Map SQL checks to business-impact areas.
BUSINESS_AREAS = {
    "MISSING CUSTOMER IDs": "Record Identity and Traceability",
    "DUPLICATE ORDER-LINE IDENTIFIERS": "Record Identity and Traceability",
    "INVALID IDENTIFIER FORMATS": "Record Identity and Traceability",
    "INVALID ORDER DATES": "Order and Transaction Accuracy",
    "ORDER DATES OUTSIDE APPROVED RANGE": "Order and Transaction Accuracy",
    "INVALID QUANTITIES": "Order and Transaction Accuracy",
    "INVALID UNIT PRICES": "Order and Transaction Accuracy",
    "INVALID ORDER STATUSES": "Order Processing and Fulfillment",
    "INVALID EMAIL ADDRESSES": "Customer Communication"
}


# Assign business priority levels.
BUSINESS_PRIORITIES = {
    "Record Identity and Traceability": "High",
    "Order and Transaction Accuracy": "High",
    "Order Processing and Fulfillment": "Medium",
    "Customer Communication": "Medium"
}


# Define recommended business actions.
RECOMMENDED_ACTIONS = {
    "Record Identity and Traceability": (
        "Investigate missing customer IDs, resolve duplicate "
        "order-line identifiers, and correct malformed identifiers "
        "before downstream processing."
    ),
    "Order and Transaction Accuracy": (
        "Review invalid dates, quantities, and prices; correct "
        "the source records and rerun validation before using "
        "the data for reporting."
    ),
    "Order Processing and Fulfillment": (
        "Review unapproved order statuses with the operations "
        "team and confirm whether they represent legitimate "
        "business states or data-entry errors."
    ),
    "Customer Communication": (
        "Validate and correct malformed email addresses before "
        "using them for customer communications."
    )
}


# Explain the potential business impact of each issue.
BUSINESS_IMPACTS = {
    "Record Identity and Traceability": (
        "Missing, duplicate, or malformed identifiers can "
        "compromise the ability to reliably identify and "
        "trace order records."
    ),
    "Order and Transaction Accuracy": (
        "Invalid dates, quantities, and prices can undermine "
        "transaction accuracy and the reliability of "
        "operational reporting."
    ),
    "Order Processing and Fulfillment": (
        "Unapproved order statuses can create inconsistencies "
        "in order tracking and operational reporting."
    ),
    "Customer Communication": (
        "Invalid email addresses may prevent successful "
        "customer communications."
    )
}


def generate_business_insights(report):
    """Transform SQL findings into prioritized business insights."""

    insights = {}

    for check in report["checks"]:
        check_name = check["check_name"]
        finding_count = check["finding_count"]

        if check_name not in BUSINESS_AREAS:
            continue

        business_area = BUSINESS_AREAS[check_name]

        if business_area not in insights:
            insights[business_area] = {
                "business_area": business_area,
                "priority": BUSINESS_PRIORITIES[business_area],
                "finding_count": 0,
                "business_impact": BUSINESS_IMPACTS[business_area],
                "recommended_action": RECOMMENDED_ACTIONS[business_area],
                "status": "Needs Review"
            }

        insights[business_area]["finding_count"] += finding_count

    return list(insights.values())