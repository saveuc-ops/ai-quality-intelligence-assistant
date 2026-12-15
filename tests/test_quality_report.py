# Tests the structure and contents of the JSON data quality report.


import json
from pathlib import Path

# Define the project and report file paths.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORT_FILE = PROJECT_ROOT / "data" / "northstar_quality_report.json"

def load_quality_report():

    """Load the generated JSON quality report."""

    with open(REPORT_FILE, "r", encoding="utf-8") as report_file:

        return json.load(report_file)


def test_quality_report_file_exists():

    """Verify that the JSON quality report was generated."""

    assert REPORT_FILE.exists()


def test_quality_report_name():

    """Verify that the report has the correct name."""

    report = load_quality_report()

    assert report["report_name"] == "Northstar Retail Data Quality Report"


def test_quality_report_contains_ten_checks():

    """Verify that the report contains all ten SQL quality checks."""

    report = load_quality_report()

    assert report["total_checks"] == 10

    assert len(report["checks"]) == 10


def test_quality_report_checks_with_findings():

    """Verify the number of checks that detected findings."""

    report = load_quality_report()

    checks_with_findings = sum(

        1

        for check in report["checks"]

        if check["finding_count"] > 0

    )

    assert report["checks_with_findings"] == 9

    assert checks_with_findings == 9


def test_quality_report_total_findings():

    """Verify that the total findings match the individual check counts."""

    report = load_quality_report()

    total_findings = sum(

        check["finding_count"]

        for check in report["checks"]

    )

    assert report["total_findings"] == 47

    assert total_findings == 47


def test_each_check_has_required_fields():

    """Verify that every SQL check contains the required fields."""

    report = load_quality_report()

    for check in report["checks"]:

        assert "check_name" in check

        assert "finding_count" in check

        assert "results" in check


def test_each_check_has_results_list():

    """Verify that every check stores its results as a list."""

    report = load_quality_report()

    for check in report["checks"]:

        assert isinstance(check["results"], list)


def test_finding_counts_are_nonnegative():

    """Verify that no SQL check reports a negative finding count."""

    report = load_quality_report()

    for check in report["checks"]:

        assert check["finding_count"] >= 0


def test_quality_report_database_filename():

    """Verify that the report identifies the correct SQLite database."""

    report = load_quality_report()

    assert report["database_file"] == "northstar_quality.db"


def test_check_results_are_dictionaries():

    """Verify that individual SQL results are stored as dictionaries."""

    report = load_quality_report()

    for check in report["checks"]:

        for result in check["results"]:

            assert isinstance(result, dict)