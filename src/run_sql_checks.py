# Executes SQL data quality checks against the SQLite database.

import json
import sqlite3

from pathlib import Path


# Define project file paths
BASE_DIR = Path(__file__).resolve().parent.parent

DB_FILE = BASE_DIR / "data" / "northstar_quality.db"

SQL_FILE = BASE_DIR / "sql" / "quality_checks.sql"

REPORT_FILE = BASE_DIR / "data" / "northstar_quality_report.json"


def run_sql_checks():
    """Connect to the SQLite database and prepare to run SQL checks."""

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    with open(SQL_FILE, mode="r", encoding="utf-8") as sql_file:
        sql_script = sql_file.read()

    # Prepare a list to store individual SQL statements
    statements = []
    # Define names for each SQL quality check
    check_names = [
        "MISSING ORDER IDs",
        "DUPLICATE ORDER-LINE IDENTIFIERS",
        "MISSING CUSTOMER IDs",
        "INVALID ORDER DATES",
        "INVALID QUANTITIES",
        "INVALID UNIT PRICES",
        "INVALID ORDER STATUSES",
        "INVALID EMAIL ADDRESSES",
        "INVALID IDENTIFIER FORMATS",
        "ORDER DATES OUTSIDE APPROVED RANGE"
    ]
    current_statement = ""

    # Separate the SQL script into individual statements
    for line in sql_script.splitlines():
        current_statement += line + "\n"

        if sqlite3.complete_statement(current_statement):
            statement = current_statement.strip()

            # Remove SQL comment lines
            sql_only = "\n".join(
                line for line in statement.splitlines()
                if not line.strip().startswith("--")
            ).strip()

            # Store valid SQL statements
            if sql_only:
                statements.append(sql_only)

            current_statement = ""

    if len(statements) != len(check_names):
        raise ValueError(
            "The number of SQL statements does not match the number of check names."
        )

    # Execute each SQL statement and retrieve its results
    check_results = []
    for index, statement in enumerate(statements):
        # Display the quality check name
        print("\n" + "=" * 50)
        print(f"CHECK {index + 1}: {check_names[index]}")
        print("=" * 50)

        cursor.execute(statement)
        results = cursor.fetchall()
        # Calculate the actual number of records with quality issues
        if (
            len(results) == 1
            and len(cursor.description) == 1
            and cursor.description[0][0].endswith("_count")
        ):
            record_count = results[0][0]
        else:
            record_count = len(results)

        print(f"Records found: {record_count}")

        # Display the results of each SQL check
        column_names = [column[0] for column in cursor.description]

        # Convert SQL results into a list of dictionaries
        result_details = [

            dict(zip(column_names, row))

            for row in results

        ]

        # Store the current check and its results
        check_results.append({

            "check_name": check_names[index],

            "finding_count": record_count,

            "results": result_details

        })


        print("\n" + " | ".join(column_names))
        print("-" * 50)

        for row in results:
            print(" | ".join(str(value) for value in row))
        
        print()

    # Calculate overall data quality summary metrics
    total_findings = sum(

        check["finding_count"]

        for check in check_results

    )

    checks_with_findings = sum(

        1

        for check in check_results

        if check["finding_count"] > 0

    )

    # Assemble the complete data quality report
    report = {

        "report_name": "Northstar Retail Data Quality Report",

        "database_file": DB_FILE.name,

        "total_checks": len(check_results),

        "checks_with_findings": checks_with_findings,

        "total_findings": total_findings,

        "checks": check_results

    }

    # Save the data quality report as a JSON file
    with open(REPORT_FILE, "w", encoding="utf-8") as report_file:

        json.dump(report, report_file, indent=4)


    print(f"\nJSON quality report saved to: {REPORT_FILE}")
    
    # Close the database connection
    connection.close()


# Run SQL quality checks when this file is executed
if __name__ == "__main__":
    run_sql_checks()