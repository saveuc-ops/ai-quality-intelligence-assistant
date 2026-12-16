# Exports structured business insights to CSV for Power BI reporting.

import csv
from pathlib import Path

from quality_intelligence import load_sql_report, generate_business_insights


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_ROOT / "data" / "northstar_business_insights.csv"


def main():
    report = load_sql_report()
    insights = generate_business_insights(report)

    fieldnames = [
        "business_area",
        "priority",
        "finding_count",
        "business_impact",
        "recommended_action",
        "status"
    ]

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(insights)

    print(f"Exported {len(insights)} business insights.")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()