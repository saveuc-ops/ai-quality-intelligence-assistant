# System Design and Technical Documentation

## 1. Project Overview

The Northstar Retail AI Quality Intelligence Assistant is an AI-assisted data quality monitoring application designed to identify data anomalies, evaluate potential business impacts, and generate actionable recommendations.

The application combines Python-based data validation, SQL quality checks, automated testing, business intelligence logic, and Google's Gemini generative AI.

The system processes 500 synthetic retail order-line records covering January through December 2025.

## 2. System Architecture

The application consists of several interconnected components:

- **Data Generation:** Creates reproducible synthetic retail order-line records.
- **Python Validation:** Identifies missing values, invalid identifiers, date errors, numeric issues, categorical errors, and invalid email addresses.
- **SQL Validation:** Performs database-level quality checks using SQLite.
- **Automated Testing:** Verifies data quality results and business intelligence functionality.
- **Quality Intelligence:** Groups SQL findings into business-impact areas, assigns priorities, and recommends corrective actions.
- **AI Integration:** Uses Google Gemini to generate business-friendly explanations of validated findings.
- **Streamlit Dashboard:** Presents quality metrics, business insights, SQL findings, and AI-generated explanations through an interactive interface.

## 3. System Data Flow

The application follows a sequential data-processing workflow:

1. **Data Generation:** The Python data generator creates a clean baseline dataset and a separate dataset containing intentionally introduced data quality defects.
2. **Python Validation:** The validation engine examines the defective dataset and identifies data quality issues.
3. **Database Loading:** The CSV dataset is loaded into a SQLite database for SQL-based validation.
4. **SQL Validation:** SQL queries execute quality checks and generate a structured JSON report containing validation findings.
5. **Quality Intelligence:** The business intelligence layer transforms SQL findings into prioritized business insights, potential impacts, and recommended actions.
6. **AI Explanation:** Google Gemini receives the generated business insights and produces business-friendly explanations.
7. **Dashboard Presentation:** Streamlit displays quality metrics, validation results, business insights, and AI-generated explanations.

The workflow separates data generation, validation, business interpretation, and presentation to support a modular application design.

## 4. Python Application Components

The Python application is organized into separate modules, each responsible for a specific function.

### 4.1 Dataset Generation

**File:** `src/generate_data.py`

Generates 500 synthetic retail order-line records using a reproducible random seed. The script produces both a clean baseline dataset and a separate dataset containing intentionally introduced data quality defects.

### 4.2 Data Quality Validation

**File:** `src/validate_data.py`

Implements Python-based validation rules to identify missing required values, duplicate identifiers, invalid identifier formats, date errors, invalid numeric values, invalid categorical values, and invalid email addresses.

The validation engine aggregates findings and generates a data quality report.

### 4.3 Database Loading

**File:** `src/load_to_sqlite.py`

Loads the generated CSV dataset into a SQLite database for database-level validation.

### 4.4 Quality Intelligence

**File:** `src/quality_intelligence.py`

Transforms SQL validation findings into business-focused insights. The module groups findings into four business areas, assigns priority levels, describes potential business impacts, and recommends corrective actions.

## 5. SQL Validation Architecture

The application uses SQLite to perform database-level data quality checks against the Northstar Retail order-line dataset.

The SQL validation process includes 10 checks covering:

- Missing order identifiers.
- Duplicate order-line identifiers.
- Missing customer identifiers.
- Invalid order dates.
- Invalid quantities.
- Invalid unit prices.
- Invalid order statuses.
- Invalid email addresses.
- Invalid identifier formats.
- Order dates outside the approved reporting period.

The SQL validation results are aggregated into a structured JSON report.

**Output File:** `data/northstar_quality_report.json`

The report contains the total number of SQL checks, the number of checks with findings, the total findings, and detailed results for each validation check.

The SQL validation report serves as the input to the Quality Intelligence layer.

### 5.1 SQL and Python Validation

Python and SQL provide complementary validation approaches.

Python validation evaluates individual records and reports affected records by defect category. SQL validation performs database-level checks and produces structured query results.

Their reported totals may differ because they use different counting methods. For example, Python counts both records involved in a duplicate identifier pair, while SQL reports the duplicate group.

## 6. Data Quality Rules

The Northstar Retail dataset contains 500 synthetic order-line records with nine fields. Eight fields are required, while email is optional.

### 6.1 Dataset Fields

| Field | Data Type | Requirement |
|---|---|---|
| order_line_id | String | Required |
| order_id | String | Required |
| customer_id | String | Required |
| order_date | Date | Required |
| product_id | String | Required |
| quantity | Integer | Required |
| unit_price | Decimal | Required |
| email | String | Optional |
| status | String | Required |

### 6.2 Validation Rules

The application enforces the following data quality rules:

1. **Required Values:** Required fields must not be missing or blank.
2. **Unique Identifiers:** Each order-line identifier must be unique.
3. **Identifier Formats:** Identifiers must follow their approved formats:
   - order_line_id: LINE followed by four digits.
   - order_id: ORD followed by four digits.
   - customer_id: CUST followed by three digits.
   - product_id: PRD followed by three digits.
4. **Valid Dates:** Order dates must represent valid calendar dates.
5. **Date Range:** Order dates must fall within January 1 through December 31, 2025.
6. **Numeric Values:** Quantity must be a positive integer, and unit_price must be a positive numeric value.
7. **Categorical Values:** Order status must match one of the six approved values: Pending, Processing, Shipped, Delivered, Cancelled, or Returned.
8. **Email Format:** Email addresses must follow a valid format when provided. Blank optional email fields are not considered defects.

### 6.3 Defect Categories

The initial dataset includes eight intentionally introduced defect categories:

- Missing required value
- Duplicate identifier
- Invalid identifier format
- Invalid date
- Date outside range
- Invalid numeric value
- Invalid categorical value
- Invalid email

The validation process identifies and reports defects without automatically modifying the original source records.

## 7. Expected Defect Distribution and Testing Strategy

### 7.1 Expected Dataset Results

The initial synthetic dataset contains 500 order-line records. Fifty records contain intentionally introduced data-quality defects, while 450 records are clean.

| Dataset Measure | Expected Result |
|---|---:|
| Total records | 500 |
| Affected records | 50 |
| Clean records | 450 |
| Percentage of affected records | 10% |

### 7.2 Expected Defect Distribution

The dataset generator introduces defects across eight approved categories.

| Defect Category | Expected Count |
|---|---:|
| Missing required value | 10 |
| Duplicate identifier records | 6 |
| Invalid identifier format | 8 |
| Invalid date | 3 |
| Date outside range | 3 |
| Invalid numeric value | 8 |
| Invalid categorical value | 6 |
| Invalid email | 6 |
| **Total affected records** | **50** |

The duplicate identifier category represents six affected records across three duplicate identifier groups. Both records in each duplicate pair are flagged by the Python validation process.

### 7.3 Independent Expected Results

The file `tests/expected_results.json` stores the expected dataset totals and defect counts separately from the validation logic.

This independent baseline allows automated tests to compare actual validation results against predefined expectations rather than relying on the validation process to determine its own accuracy.

### 7.4 Automated Testing

Automated tests are implemented using `pytest` in `tests/test_data_quality.py`.

The test suite verifies:

- Total dataset record count.
- Number of affected and clean records.
- Defect counts across all eight categories.
- Number of duplicate identifier groups.
- Treatment of blank optional email values.
- Acceptance of repeated order IDs.
- Absence of defects in the clean baseline dataset.
- Generation and completeness of business insights.
- Business-area finding totals and priority assignments.

The latest test run completed successfully with **37 tests passed**.

To execute the test suite, run:

```powershell
python -m pytest tests/ -v
```

### 7.5 Python and SQL Result Interpretation

Python and SQL validation results use different counting methods.

The Python validation report identifies 50 affected records. The SQL report contains 47 findings. These figures are not directly interchangeable: SQL findings can include multiple issues associated with a record, and duplicate identifiers are counted as three duplicate groups rather than six affected records.

Both reports provide complementary views of the dataset's quality.

## 8. Gemini AI Integration

### 8.1 AI Integration Overview

The application uses the Google Gemini API to generate business-friendly explanations of data-quality findings.

The AI integration receives structured business insights from the Quality Intelligence component and translates technical findings into explanations that are easier for business stakeholders to understand.

The AI component supports interpretation and communication. It does not replace Python validation, SQL checks, or automated testing.

### 8.2 Gemini Integration Component

**File:** `src/gemini_explainer.py`

This module is responsible for:

- Connecting to the Google Gemini API.
- Preparing business insights for AI processing.
- Sending structured information to the selected Gemini model.
- Returning AI-generated explanations to the Streamlit dashboard.

The application uses the `gemini-3.1-flash-lite` model.

### 8.3 API Key Management

The Gemini API key is stored in a local `.env` file as an environment variable named `GEMINI_API_KEY`.

The application uses `python-dotenv` to load the environment variable.

The API key is not embedded directly in the application source code and the `.env` file is excluded from version control through `.gitignore`.

### 8.4 Prompt Design and Grounding

The AI prompt provides Gemini with the business insights generated by the application.

The prompt is designed to keep explanations grounded in the supplied findings and discourage unsupported assumptions.

Gemini is asked to explain:

- The business area affected.
- The potential business impact.
- The significance of the identified findings.
- Recommended actions for review.

AI-generated explanations are intended to clarify existing results, not introduce new validation findings or change the underlying data.

### 8.5 Responsible AI and Human Review

The application uses AI as a decision-support tool rather than an autonomous correction system.

Key safeguards include:

- Python and SQL remain responsible for identifying data-quality issues.
- Business insights are generated from structured validation results.
- AI explanations are based on the information supplied to the model.
- Potential business impacts are not presented as confirmed financial losses or operational outcomes.
- Recommended corrective actions require human review and approval.
- Original source records are not automatically modified by the AI component.

The final responsibility for interpreting findings and approving corrective actions remains with the business user.

## 9. Streamlit Dashboard

### 9.1 Dashboard Overview

The application uses Streamlit to provide an interactive interface for reviewing data-quality results and business insights.

The dashboard brings together dataset metrics, SQL validation results, business impact analysis, and AI-generated explanations in one location.

**File:** `app.py`

### 9.2 Dataset Summary Metrics

The dashboard displays four primary metrics:

| Metric | Value | Description |
|---|---:|---|
| Total Records | 500 | Total order-line records analyzed |
| Affected Records | 50 | Records containing identified data-quality defects |
| Clean Records | 450 | Records without identified defects in the Python validation baseline |
| SQL Findings | 47 | Total findings reported by SQL validation |

These metrics provide a high-level view of the dataset's quality. SQL findings are presented separately from affected records because they use different counting methods.

### 9.3 Business Impact Analysis

The dashboard groups SQL findings into four business areas.

| Business Area | Findings | Priority |
|---|---:|---|
| Record Identity and Traceability | 21 | High |
| Order and Transaction Accuracy | 14 | High |
| Order Processing and Fulfillment | 6 | Medium |
| Customer Communication | 6 | Medium |

Each business area includes:

- Assigned priority.
- Potential business impact.
- Recommended corrective action.
- Review status.

The initial review status for each business insight is `Needs Review`.

### 9.4 SQL Validation Details

An expandable dashboard section provides visibility into the SQL validation process.

It displays:

- Total SQL checks executed.
- Number of checks with findings.
- Total SQL findings.
- Individual check names and finding counts.

The dashboard presents all 10 SQL checks, including checks that returned zero findings.

### 9.5 AI-Generated Explanations

Users can request an AI-generated explanation of the business insights through an interactive dashboard button.

The explanation is generated using the Gemini integration and displayed within the dashboard for stakeholder review.

### 9.6 Dashboard Purpose

The dashboard is designed to make technical data-quality results easier to interpret and act upon.

It connects validation results with business context, helping users identify areas requiring attention and understand potential corrective actions.

## 10. Limitations and Future Enhancements

### 10.1 Current System Limitations

The current application is a prototype developed using a synthetic retail dataset. It demonstrates data-quality validation, business impact analysis, and AI-assisted explanations but has several limitations.

- **Synthetic data:** The application uses generated records rather than live production data.
- **Fixed dataset:** The current workflow analyzes a predefined dataset rather than continuously monitoring incoming records.
- **Rule-based validation:** Data-quality checks are based on predefined rules and do not automatically discover every possible anomaly.
- **AI dependency:** AI-generated explanations require access to the Gemini API and an available API connection.
- **Human review:** Recommended corrective actions require business review and are not automatically applied to source records.
- **Dashboard reporting:** The current dashboard presents results from the project's generated validation reports rather than operating as a continuous monitoring service.

### 10.2 Potential Future Enhancements

Future development could expand the application through:

- Integration with live retail or enterprise data sources.
- Scheduled data-quality monitoring and automated reporting.
- Additional validation rules and anomaly-detection techniques.
- Historical trend analysis to track data quality over time.
- Enhanced dashboard filtering and reporting capabilities.
- Exportable quality reports for business stakeholders.
- Workflow support for tracking issue resolution and corrective actions.
- Additional safeguards and evaluation methods for AI-generated explanations.

### 10.3 Project Development Direction

The current implementation establishes a modular foundation that separates data generation, validation, SQL analysis, business intelligence, AI explanations, and dashboard presentation.

Future enhancements can build on these components without requiring the entire application to be redesigned.