# Main Streamlit application for the Northstar Retail AI Quality Intelligence Assistant.

import streamlit as st
import json
from pathlib import Path
from src.quality_intelligence import generate_business_insights
from src.gemini_explainer import explain_business_insights
import plotly.express as px

# Configure the dashboard page.
st.set_page_config(
    page_title="Northstar Retail | AI Quality Intelligence",
    page_icon="📊",
    layout="wide"
)


# Display project information in the sidebar.
st.sidebar.title("Northstar Retail")
st.sidebar.caption("AI Quality Intelligence Assistant")

st.sidebar.divider()

st.sidebar.subheader("Project Overview")
st.sidebar.write("Dataset: 500 synthetic order-line records")
st.sidebar.write("Reporting Period: January–December 2025")
st.sidebar.write("Validation: Python and SQL")
st.sidebar.write("AI Engine: Google Gemini")

# Display the dashboard title and introduction.
st.title("Northstar Retail")
st.subheader("AI Quality Intelligence Assistant")

st.write(
    "An intelligent data quality monitoring application "
    "that identifies data issues, prioritizes business risks, "
    "and generates AI-powered explanations."
)


# Define the project file locations.
PROJECT_ROOT = Path(__file__).resolve().parent
EXPECTED_RESULTS_PATH = PROJECT_ROOT / "tests" / "expected_results.json"
SQL_REPORT_PATH = PROJECT_ROOT / "data" / "northstar_quality_report.json"

# Load the expected dataset results.
with EXPECTED_RESULTS_PATH.open("r", encoding="utf-8") as file:
    expected_results = json.load(file)

# Load the SQL quality report.
with SQL_REPORT_PATH.open("r", encoding="utf-8") as file:
    sql_report = json.load(file)

# Extract the dashboard metrics.
total_records = expected_results["dataset"]["total_records"]
affected_records = expected_results["dataset"]["affected_records"]
clean_records = expected_results["dataset"]["clean_records"]
total_findings = sql_report["total_findings"]
# Determine the overall data quality status.
if affected_records > 0:
    data_quality_status = "Issues Detected"
else:
    data_quality_status = "No Issues Detected"

# Display the data quality overview.
st.divider()
st.header("Data Quality Overview")
# Display the overall data quality status.
if data_quality_status == "Issues Detected":
    st.warning(f"Data Quality Status: {data_quality_status}")
else:
    st.success(f"Data Quality Status: {data_quality_status}")
    

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Records",
    total_records,
    help="Total order-line records in the 2025 dataset."
)

col2.metric(
    "Affected Records",
    affected_records,
    help="Records identified as having one or more data-quality defects in the Python validation baseline."
)

col3.metric(
    "Clean Records",
    clean_records,
    help="Records with no data-quality findings in the Python validation baseline."
)

col4.metric(
    "SQL Findings",
    total_findings,
    help="Total findings across SQL validation checks. A finding is not necessarily a unique affected record."
)


# Generate prioritized business insights from the SQL report.
business_insights = generate_business_insights(sql_report)


# Prepare business-area findings for the dashboard chart.
chart_data = {
    "Business Area": [
        insight["business_area"] for insight in business_insights
    ],
    "Findings": [
        insight["finding_count"] for insight in business_insights
    ]
}


# Display prioritized business insights.
st.divider()
st.header("Business Impact Analysis")


# Display findings by business area.

st.subheader("Findings by Business Area")

fig = px.bar(
    chart_data,
    x="Findings",
    y="Business Area",
    orientation="h",
    text="Findings"
)

fig.update_layout(
    height=350,
    margin=dict(l=220, r=30, t=20, b=40),
    yaxis=dict(automargin=True),
    xaxis_title="Number of Findings",
    yaxis_title="",
    showlegend=False
    
)

st.plotly_chart(fig, use_container_width=True)


# Display detailed SQL validation results.
with st.expander("SQL Validation Details"):

    st.write(f"Total SQL Checks: {sql_report['total_checks']}")

    st.write(
        f"Checks with Findings: {sql_report['checks_with_findings']}"
    )

    st.write(f"Total Findings: {sql_report['total_findings']}")

    # Prepare individual SQL check results for display.
    sql_check_data = [
        {
            "SQL Check": check["check_name"],
            "Findings": check["finding_count"]
        }
        for check in sql_report["checks"]
    ]
    # Display individual SQL validation results.
    st.dataframe(
        sql_check_data,
        hide_index=True,
        use_container_width=True
    )


st.divider()


for insight in business_insights:
    st.subheader(insight["business_area"])

    # Display priority and finding count.
    if insight["priority"] == "High":
        st.error(f"High Priority | {insight['finding_count']} Findings")
    else:
        st.warning(f"Medium Priority | {insight['finding_count']} Findings")

    st.write(f"**Potential Business Impact:** {insight['business_impact']}")
    st.write(f"**Recommended Action:** {insight['recommended_action']}")
    st.write(f"**Status:** {insight['status']}")

    st.divider()


# Display the Gemini AI explanation section.
st.divider()
st.header("AI-Powered Business Explanation")

st.write(
    "Generate an AI-powered explanation of the validated "
    "business insights using Google Gemini."
)

# Initialize session state for the AI explanation.
if "ai_explanation" not in st.session_state:
    st.session_state.ai_explanation = None

if "ai_error" not in st.session_state:
    st.session_state.ai_error = None


# Generate a new AI explanation when requested.
if st.button("Generate AI Explanation"):
    with st.spinner("Gemini is analyzing the business insights..."):
        try:
            st.session_state.ai_explanation = explain_business_insights(
                business_insights
            )
            st.session_state.ai_error = None

        except Exception:
            st.session_state.ai_error = (
                "Gemini could not generate an explanation. "
                "Please check your connection and try again."
            )


# Display any Gemini error message.
if st.session_state.ai_error:
    st.error(st.session_state.ai_error)


# Display the saved AI explanation.
if st.session_state.ai_explanation:
    st.markdown(st.session_state.ai_explanation)