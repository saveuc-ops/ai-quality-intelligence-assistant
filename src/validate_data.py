# Run Python quality checks

import csv
import re # Checks identifier formats and email patterns
from datetime import datetime, date
from collections import Counter

# Dataset configuration
INPUT_FILE = "data/northstar_retail_orders.csv"

START_DATE = date(2025, 1, 1)
END_DATE = date(2025, 12, 31)

# Required fields
REQUIRED_FIELDS = [
    "order_line_id",
    "order_id",
    "customer_id",
    "order_date",
    "product_id",
    "quantity",
    "unit_price",
    "status"
]

# Identifier formats
IDENTIFIER_PATTERNS = {
    "order_line_id": r"^LINE\d{4}$",
    "order_id": r"^ORD\d{4}$",
    "customer_id": r"^CUST\d{3}$",
    "product_id": r"^PRD\d{3}$"
}

# Approved order statuses
VALID_STATUSES = {
    "Pending",
    "Processing",
    "Shipped",
    "Delivered",
    "Cancelled",
    "Returned"
}


def load_dataset():
    """Load the defective retail orders dataset."""

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    return records


def check_missing_required_values(records):
    """Identify records with missing required values."""

    findings = []

    for row_number, record in enumerate(records, start=2):
        for field in REQUIRED_FIELDS:
            value = record[field]

            if value is None or value.strip() == "":
                findings.append({
                    "row_number": row_number,
                    "field": field,
                    "category": "Missing required value",
                    "value": value
                })

    return findings


def check_identifier_formats(records):
    """Identify records with incorrectly formatted identifiers."""

    findings = []

    for row_number, record in enumerate(records, start=2):
        for field, pattern in IDENTIFIER_PATTERNS.items():
            value = record[field]

            # Skip missing values; another check handles those.
            if value is None or value.strip() == "":
                continue

            if not re.fullmatch(pattern, value):
                findings.append({
                    "row_number": row_number,
                    "field": field,
                    "category": "Invalid identifier format",
                    "value": value
                })

    return findings


def check_duplicate_identifiers(records):
    """Identify all records involved in duplicate order-line IDs."""

    findings = []

    id_counts = Counter(
        record["order_line_id"]
        for record in records
        if record["order_line_id"].strip() != ""
    )

    for row_number, record in enumerate(records, start=2):
        identifier = record["order_line_id"]

        if identifier.strip() != "" and id_counts[identifier] > 1:
            findings.append({
                "row_number": row_number,
                "field": "order_line_id",
                "category": "Duplicate identifier",
                "value": identifier
            })

    return findings


def check_dates(records):
    """Identify invalid dates and dates outside the approved range."""

    findings = []

    for row_number, record in enumerate(records, start=2):
        value = record["order_date"]

        # Skip missing dates; the missing-value check handles those.
        if value is None or value.strip() == "":
            continue

        try:
            parsed_date = datetime.strptime(value, "%Y-%m-%d").date()

        except ValueError:
            findings.append({
                "row_number": row_number,
                "field": "order_date",
                "category": "Invalid date",
                "value": value
            })
            continue

        if parsed_date < START_DATE or parsed_date > END_DATE:
            findings.append({
                "row_number": row_number,
                "field": "order_date",
                "category": "Date outside range",
                "value": value
            })

    return findings


def check_numeric_values(records):
    """Identify invalid quantity and unit-price values."""

    findings = []

    for row_number, record in enumerate(records, start=2):

        # Validate quantity
        quantity = record["quantity"]

        if quantity.strip() != "":
            try:
                parsed_quantity = int(quantity)

                if parsed_quantity <= 0:
                    raise ValueError

            except ValueError:
                findings.append({
                    "row_number": row_number,
                    "field": "quantity",
                    "category": "Invalid numeric value",
                    "value": quantity
                })

        # Validate unit price
        unit_price = record["unit_price"]

        if unit_price.strip() != "":
            try:
                parsed_price = float(unit_price)

                if parsed_price <= 0:
                    raise ValueError

            except ValueError:
                findings.append({
                    "row_number": row_number,
                    "field": "unit_price",
                    "category": "Invalid numeric value",
                    "value": unit_price
                })

    return findings


def check_categorical_values(records):
    """Identify values that are not in the approved order statuses."""

    findings = []

    for row_number, record in enumerate(records, start=2):
        value = record["status"]

        # Skip missing values; the missing-value check handles those.
        if value is None or value.strip() == "":
            continue

        if value not in VALID_STATUSES:
            findings.append({
                "row_number": row_number,
                "field": "status",
                "category": "Invalid categorical value",
                "value": value
            })

    return findings


def check_email_addresses(records):
    """Identify email addresses with invalid formats."""

    findings = []

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    for row_number, record in enumerate(records, start=2):
        value = record["email"]

        # Email is optional, so skip blank values.
        if value is None or value.strip() == "":
            continue

        if not re.fullmatch(email_pattern, value):
            findings.append({
                "row_number": row_number,
                "field": "email",
                "category": "Invalid email",
                "value": value
            })

    return findings


def validate_dataset(records):
    """Run all data-quality checks and return combined findings."""

    findings = []

    findings.extend(check_missing_required_values(records))
    findings.extend(check_duplicate_identifiers(records))
    findings.extend(check_identifier_formats(records))
    findings.extend(check_dates(records))
    findings.extend(check_numeric_values(records))
    findings.extend(check_categorical_values(records))
    findings.extend(check_email_addresses(records))

    return findings


def generate_report(records, findings):
    """Display a summary of the data-quality validation results."""

    defect_counts = Counter(
        finding["category"] for finding in findings
    )

    affected_rows = {
        finding["row_number"] for finding in findings
    }

    total_records = len(records)
    affected_records = len(affected_rows)
    clean_records = total_records - affected_records

    print("\nNORTHSTAR RETAIL DATA QUALITY REPORT")
    print("=" * 45)

    print("\nDATASET SUMMARY")
    print("Total records:", total_records)
    print("Affected records:", affected_records)
    print("Clean records:", clean_records)

    print("\nDEFECT DISTRIBUTION")

    for category, count in defect_counts.items():
        print(f"{category}: {count}")

    print("\nTOTAL DEFECT FINDINGS:", len(findings))


if __name__ == "__main__":

    # Load the defective dataset
    dataset = load_dataset()

    # Run all validation checks
    findings = validate_dataset(dataset)

    # Generate the data-quality report
    generate_report(dataset, findings)