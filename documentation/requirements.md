# AI Quality Intelligence Assistant

*Business Requirements Document*

Project: AI Quality Intelligence Assistant
Business: Northstar Retail (Fictional)
Version: 1.0
Date: December 11, 2026
Project Track: Forward Deployed Engineering

## 1. Business Problem
Northstar Retail relies on order and customer data to support daily business operations and reporting.
However, inaccurate, incomplete, duplicated, or improperly formatted data can lead to unreliable reporting, operational inefficiencies, and poor business decisions.
Business users need a simple way to identify data quality problems, understand their potential business impact, and determine what corrective actions should be taken.
Currently, identifying these issues may require manual inspection and technical assistance.


## 2. Project Objective
Develop an AI-assisted Data Quality Intelligence Assistant that analyzes uploaded CSV files, identifies data quality issues, calculates measurable quality metrics, and translates technical findings into understandable business explanations.
The application will combine deterministic Python-based validation with generative AI to help business users understand and prioritize data quality issues.


## 3. Target Users
- Business analysts
- Data analysts
- Quality assurance professionals
- Data operations teams
- Business stakeholders


## 4. Initial Dataset

The project will use a synthetic retail order-line dataset created for Northstar Retail. Each row will represent one product line within a customer order. An order may contain multiple products, so multiple rows may share the same `order_id`.
The initial dataset will contain 500 records covering the historical calendar year January 1, 2025, through December 31, 2025.
The dataset will intentionally include controlled data-quality defects to demonstrate the assistant's profiling, validation, reporting, and explanation capabilities.

### 4.1 Dataset Fields and Data Types

The dataset will contain the following nine fields:

| Field | Data Type | Required? | Description | Example |
|---|---|---|---|---|
| `order_line_id` | String | Yes | Unique identifier for each order line | `LINE0001` |
| `order_id` | String | Yes | Order identifier | `ORD1001` |
| `customer_id` | String | Yes | Customer identifier | `CUST501` |
| `order_date` | Date | Yes | Date the order was placed | `2025-01-15` |
| `product_id` | String | Yes | Product identifier | `PRD101` |
| `quantity` | Integer | Yes | Number of units ordered | `3` |
| `unit_price` | Decimal | Yes | Price per unit | `29.99` |
| `email` | String | No | Customer email address | `customer@example.com` |
| `status` | Categorical | Yes | Current order status | `Delivered` |

### 4.2 Required and Optional Fields

Eight fields are required:

- `order_line_id`
- `order_id`
- `customer_id`
- `order_date`
- `product_id`
- `quantity`
- `unit_price`
- `status`

The `email` field is optional. A missing `email` address will not be considered a data-quality defect. However, when an `email` address is provided, it must follow a valid `email` format.
Missing values in required fields will be reported as data-quality findings. The assistant will not automatically populate or modify missing values.

### 4.3 Identifier Formats

Identifiers will follow consistent formats:

| Field | Expected Format | Example |
|---|---|---|
| `order_line_id` | LINE + 4 digits | LINE0001 |
| `order_id` | ORD + 4 digits | ORD1001 |
| `customer_id` | CUST + 3 digits | CUST501 |
| `product_id` | PRD + 3 digits | PRD101 |

The `order_line_id` must be unique across all records. Duplicate `order_id` values are permitted because an order may contain multiple product lines.

### 4.4 Approved Order Status Values

The `status` field must contain one of the following approved values:

- `Pending`
- `Processing`
- `Shipped`
- `Delivered`
- `Cancelled`
- `Returned`

Values outside this approved list will be flagged as invalid categorical values.

### 4.5 Initial Validation Rules

The assistant will apply the following validation rules:

- Required fields must not contain missing or blank values.
- `order_line_id` must be unique.
- Identifiers must follow their expected formats.
- `order_date` must be a valid calendar date within the 2025 reporting period.
- `quantity` must be a positive whole number.
- `unit_price` must be a numeric amount greater than zero.
- `email` must follow a valid format when provided.
- `status` must match one of the six approved values.
- Repeated `order_id` values must not be incorrectly flagged as duplicates.

### 4.6 Intentionally Introduced Data-Quality Defects

The synthetic dataset will intentionally contain eight categories of data-quality defects:

1. **Missing required value:** A required field contains a missing or blank value.
2. **Duplicate identifier:** An `order_line_id` appears more than once.
3. **Invalid identifier format:** An identifier does not follow its expected format.
4. **Invalid date:** A date value cannot be interpreted as a valid calendar date.
5. **Date outside range:** A valid calendar date falls outside the approved 2025 reporting period.
6. **Invalid numeric value:** A quantity or unit price violates its validation rules.
7. **Invalid categorical value:** An order status does not match an approved value.
8. **Invalid email format:** A provided `email` address does not follow a valid format.

### 4.7 Initial Defect Distribution

Approximately 10% of the 500 records, or 50 records, will contain intentional data-quality defects.

The initial target distribution is:

| Defect Category | Target Affected Records |
|---|---:|
| Missing required values | 10 |
| Duplicate `order_line_id` | 6 |
| Invalid identifier formats | 8 |
| Invalid dates | 3 |
| Dates outside reporting range | 3 |
| Invalid numeric values | 8 |
| Invalid categorical values | 6 |
| Invalid `email` formats | 6 |
| **Total** | **50** |


The six records affected by duplicate identifiers will consist of three duplicate pairs. Both records in each pair must be flagged.
For the initial dataset, each problematic record will have one primary intentional defect. This will provide a predictable testing baseline. Additional scenarios involving multiple defects within a single record may be introduced during later testing.
Missing optional `email` values will be included in otherwise valid records and will not count toward the 50 problematic records.

### 4.8 Dataset Testing Purpose

These intentional defects will be used to test the assistant's ability to:

- Profile and validate uploaded data.
- Identify missing, duplicate, and invalid values.
- Distinguish valid repeated order IDs from duplicate order-line identifiers.
- Calculate data-quality metrics and identify affected records.
- Summarize findings by defect category.
- Explain detected issues in clear business language.
- Produce transparent and reproducible data-quality reports.

The dataset will also provide a known expected-results baseline for automated testing. The assistant's reported findings will be compared against the defects deliberately introduced into the synthetic data.


## 5. Functional Requirements
FR-01: CSV Upload
Users must be able to upload a CSV file through the application.

FR-02: Data Profiling
The application must display:
- Total number of records
- Total number of columns
- Column names and data types
- Missing-value counts
- Basic numerical summaries

FR-03: Data Quality Validation
The application must identify:
- Missing required values
- Duplicate order identifiers
- Invalid date formats
- Non-positive order quantities
- Negative unit prices
- Invalid `email` formats
- Unsupported order statuses

FR-04: Quality Metrics
The application must calculate data quality metrics using documented, deterministic rules.

FR-05: AI Explanations
The AI component must explain validated findings in plain business language and recommend potential corrective actions.
AI-generated explanations must be grounded in actual validation results.

FR-06: Findings Report
Users must be able to review and download a report containing data quality findings and metrics.

FR-07: Dashboard
The project will include a Power BI dashboard to visualize data quality metrics, issue categories, and trends where applicable.


## 6. Data Quality and AI Guardrails
- Python and SQL validation logic will determine actual data quality findings.
- AI will explain findings but will not independently determine record counts or validation results.
- AI must not invent data quality issues.
- AI recommendations must reference the supplied validation results.
- Synthetic data will be used throughout development and demonstrations.
- API keys and credentials must never be committed to GitHub.


## 7. Non-Functional Requirements
- The application should have a simple, user-friendly interface.
- Validation results should be repeatable and consistent.
- The application should handle missing and unexpected input gracefully.
- Code should be organized into reusable modules.
- Automated tests should cover validation logic.
- Project documentation should explain architecture, requirements, and testing.


## 8. Success Criteria
The MVP will be considered successful when:
    1. A user can upload a valid CSV file.
    2. The application profiles the uploaded dataset.
    3. The validation engine identifies the defined data quality issues.
    4. Quality metrics are calculated consistently.
    5. AI explanations accurately reflect the validation results.
    6. A downloadable findings report is available.
    7. Automated tests demonstrate that validation rules work as expected.
    8. Project documentation and a Power BI dashboard are available.


## 9. Proposed Technology Stack

- **Python:** Data processing and validation
- **Pandas:** Data profiling and analysis
- **SQL / SQLite:** Database queries and validation
- **Streamlit:** User interface
- **AI Provider:** AI-powered explanations
- **Pytest:** Automated testing
- **Power BI:** Data visualization and reporting
- **GitHub:** Version control


## 10. Project Scope

Included in MVP:
- CSV ingestion
- Data profiling
- Automated data quality checks
- Deterministic quality metrics
- AI-assisted explanations
- Downloadable findings report
- Power BI dashboard
- Automated testing

Outside initial MVP scope:
- Live production database connections
- Automated correction of source records
- Real-time data monitoring
- Multiple AI provider integrations
- Production deployment and enterprise authentication


Document Status: Initial requirements baseline. Requirements may be refined as development and testing progress.