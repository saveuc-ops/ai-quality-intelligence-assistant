# Reads the expected-results file.
import json
# Helps locate project files reliably.
from pathlib import Path

from src.validate_data import (
    # Loads the defective CSV dataset
    load_dataset,
    # Runs all our validation checks.
    validate_dataset
)

from collections import Counter

import csv

from src.quality_intelligence import load_sql_report, generate_business_insights


# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load the independent expected-results baseline
EXPECTED_RESULTS_FILE = PROJECT_ROOT / "tests" / "expected_results.json"

with open(EXPECTED_RESULTS_FILE, "r", encoding="utf-8") as file:
    EXPECTED_RESULTS = json.load(file)


# Load the dataset and run the validation checks
RECORDS = load_dataset()
FINDINGS = validate_dataset(RECORDS)


def test_dataset_total_records():
    assert len(RECORDS) == EXPECTED_RESULTS["dataset"]["total_records"]


def test_affected_records():
    affected_rows = {
        finding["row_number"] for finding in FINDINGS
    }

    assert len(affected_rows) == EXPECTED_RESULTS["dataset"]["affected_records"]


def test_clean_records():
    affected_rows = {
        finding["row_number"] for finding in FINDINGS
    }

    clean_records = len(RECORDS) - len(affected_rows)

    assert clean_records == EXPECTED_RESULTS["dataset"]["clean_records"]


def test_defect_category_counts():
    defect_counts = Counter(
        finding["category"] for finding in FINDINGS
    )

    assert defect_counts["Missing required value"] == EXPECTED_RESULTS["defects"]["missing_required_value"]
    assert defect_counts["Duplicate identifier"] == EXPECTED_RESULTS["defects"]["duplicate_identifier_records"]
    assert defect_counts["Invalid identifier format"] == EXPECTED_RESULTS["defects"]["invalid_identifier_format"]
    assert defect_counts["Invalid date"] == EXPECTED_RESULTS["defects"]["invalid_date"]
    assert defect_counts["Date outside range"] == EXPECTED_RESULTS["defects"]["date_outside_range"]
    assert defect_counts["Invalid numeric value"] == EXPECTED_RESULTS["defects"]["invalid_numeric_value"]
    assert defect_counts["Invalid categorical value"] == EXPECTED_RESULTS["defects"]["invalid_categorical_value"]
    assert defect_counts["Invalid email"] == EXPECTED_RESULTS["defects"]["invalid_email"]


def test_duplicate_identifier_groups():
    identifier_counts = Counter(
        record["order_line_id"] for record in RECORDS
    )

    duplicate_groups = sum(
        1 for count in identifier_counts.values() if count > 1
    )

    assert duplicate_groups == EXPECTED_RESULTS["defects"]["duplicate_identifier_groups"]


def test_blank_optional_email_is_not_flagged():
    test_record = RECORDS[0].copy()
    test_record["email"] = ""

    findings = validate_dataset([test_record])

    email_findings = [
        finding for finding in findings
        if finding["category"] == "Invalid email"
    ]

    assert len(email_findings) == 0


def test_repeated_order_ids_are_not_flagged():
    findings = validate_dataset(RECORDS)

    order_id_findings = [
        finding for finding in findings
        if finding["field"] == "order_id"
        and finding["category"] == "Duplicate identifier"
    ]

    assert len(order_id_findings) == 0


def test_clean_dataset_has_no_defects():
    clean_file = PROJECT_ROOT / "data" / "northstar_retail_orders_clean.csv"

    with open(clean_file, "r", newline="", encoding="utf-8") as file:
        clean_records = list(csv.DictReader(file))

    findings = validate_dataset(clean_records)

    assert len(clean_records) == 500
    assert len(findings) == 0


def test_four_business_insights_are_generated():

    report = load_sql_report()

    insights = generate_business_insights(report)

    assert len(insights) == 4


def test_business_insight_finding_total_matches_sql_report():

    report = load_sql_report()

    insights = generate_business_insights(report)

    insight_total = sum(
        item["finding_count"] for item in insights
    )

    assert insight_total == report["total_findings"]

    assert insight_total == 47


def test_business_insight_finding_total_matches_sql_report():

    report = load_sql_report()

    insights = generate_business_insights(report)

    insight_total = sum(
        item["finding_count"] for item in insights
    )

    assert insight_total == report["total_findings"]

    assert insight_total == 47


def test_business_area_priorities():

    report = load_sql_report()

    insights = generate_business_insights(report)

    actual_priorities = {
        item["business_area"]: item["priority"]
        for item in insights
    }

    expected_priorities = {
        "Record Identity and Traceability": "High",
        "Order and Transaction Accuracy": "High",
        "Order Processing and Fulfillment": "Medium",
        "Customer Communication": "Medium"
    }

    assert actual_priorities == expected_priorities


def test_business_insights_include_required_details():

    report = load_sql_report()

    insights = generate_business_insights(report)

    for item in insights:
        assert item["business_impact"].strip() != ""
        assert item["recommended_action"].strip() != ""
        assert item["status"] == "Needs Review"


def test_business_area_finding_counts():

    report = load_sql_report()

    insights = generate_business_insights(report)

    actual_counts = {
        item["business_area"]: item["finding_count"]
        for item in insights
    }

    expected_counts = {
        "Record Identity and Traceability": 21,
        "Order and Transaction Accuracy": 14,
        "Order Processing and Fulfillment": 6,
        "Customer Communication": 6
    }

    assert actual_counts == expected_counts