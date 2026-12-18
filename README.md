# AI Quality Intelligence Assistant

An AI-assisted data quality intelligence application that uses Python, SQL and generative AI to identify data anomalies, explain business impact and recommend corrective actions.

## Project Overview

The AI Quality Intelligence Assistant demonstrates how data quality
validation can be transformed into actionable business intelligence.

Retail organizations need reliable order data to support reporting and operations. However, identifying data quality issues is only part of the challenge; understanding their potential business impact and determining appropriate corrective actions is equally important.

Built around a fictional retail company, Northstar Retail, the
application analyzes 500 synthetic order-line records covering
January through December 2025.

The system combines Python-based validation, SQL quality checks,
automated testing, and Google's Gemini generative AI to identify
data quality issues, organize findings by business impact, and
generate business-friendly explanations.

The application presents these insights through interactive Streamlit and Power BI dashboards.

## How It Works

The application follows a multi-stage data quality and intelligence workflow:

1. **Data Generation:** Generates 500 synthetic retail order-line records for analysis.
2. **Python Validation:** Applies data quality rules to identify missing values, duplicate identifiers, invalid formats, and other data defects.
3. **SQL Validation:** Loads the dataset into SQLite and executes 10 SQL-based data quality checks.
4. **Quality Intelligence:** Uses `quality_intelligence.py` to map SQL findings to business-impact areas, assign priority levels, explain potential business impact, and define recommended business actions.
5. **AI-Powered Explanations:** Uses Google Gemini to generate business-friendly explanations of validated findings.
6. **Business Intelligence:** Presents quality metrics, prioritized findings, and recommended actions through Streamlit and Power BI dashboards.

## Project Results

The Northstar Retail AI Quality Intelligence Assistant demonstrates the following results:

- **500 synthetic records analyzed:** Generated a retail order-line dataset covering 12 months of activity.
- **50 records affected:** Identified records containing data quality issues through Python validation.
- **10 SQL quality checks:** Executed SQL-based checks to identify and report data quality findings.
- **37 automated tests passed:** Verified application functionality and data quality validation logic.
- **4 business-impact categories:** Organized quality findings into business areas with assigned priority levels and recommended actions.

## Application Screenshots

### 1. Streamlit Dashboard Overview
![Northstar dashboard overview](screenshots/streamlit_overview.png)

### 2. Business Area Analysis
![Findings by business area](screenshots/streamlit_business_area_analysis.png)

### 3. High-Priority Findings
![High-priority findings and recommended actions](screenshots/streamlit_high_priority_findings.png)

### 4. Medium-Priority Findings
![Medium-priority findings and recommended actions](screenshots/streamlit_medium_priority_findings.png)

### 5. Gemini AI Explanations
![Gemini AI explanations 1 and 2](screenshots/streamlit_gemini_explanations_1_2.png)

![Gemini AI explanations 3 and 4](screenshots/streamlit_gemini_explanations_3_4.png)

### Power BI Dashboard

The Power BI dashboard provides a business intelligence view of data quality findings, business impact areas, priority levels, and recommended corrective actions.

![Northstar Retail Power BI Dashboard](screenshots/powerbi_dashboard.png)

## Key Features

- Generates a reproducible dataset of 500 synthetic retail order-line records.
- Identifies data quality defects using Python validation.
- Performs 10 SQL-based data quality checks.
- Uses automated tests to verify validation results and business insights.
- Groups findings into four business-impact areas and assigns risk-based priorities.
- Uses Google Gemini to generate business-friendly explanations.
- Displays quality metrics, findings, and recommended actions in an interactive Streamlit dashboard.
- Provides a Power BI dashboard displaying quality metrics, business priorities, and recommended corrective actions.

## Technology Stack

- **Python:** Dataset generation, data validation, and business intelligence logic.
- **SQL / SQLite:** Database storage and SQL-based quality checks.
- **pytest:** Automated testing.
- **Google Gemini API:** AI-powered business explanations.
- **Streamlit:** Interactive application and dashboard.
- **Power BI:** Business intelligence dashboard and data visualization.
- **python-dotenv:** Secure environment variable management.
- **Git and GitHub:** Version control and project hosting.

## Project Structure

```text
ai-quality-intelligence-assistant/
│
├── data/
│   ├── northstar_retail_orders.csv
│   ├── northstar_retail_orders_clean.csv
│   ├── northstar_quality.db
│   ├── northstar_quality_report.json
│   └── northstar_business_insights.csv
│
├── documentation/
│   ├── requirements.md
│   └── system_design.md
│
├── powerbi/
│   └── Northstar_Retail_Quality_Intelligence_Dashboard.pbix
│
├── sql/
│   └── quality_checks.sql
│
├── src/
│   ├── generate_data.py
│   ├── verify_dataset.py
│   ├── validate_data.py
│   ├── load_to_sqlite.py
│   ├── run_sql_checks.py
│   ├── quality_intelligence.py
│   ├── gemini_explainer.py
│   └── export_business_insights.py
│
├── tests/
│   ├── expected_results.json
│   └── test_data_quality.py
│
├── .gitignore              # Excludes local environment files and secrets
├── app.py
├── requirements.txt
└── README.md
```

## Getting Started

Follow these steps to set up and run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/saveuc-ops/ai-quality-intelligence-assistant.git
```
```bash
cd ai-quality-intelligence-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Create a `.env` file in the project root directory and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 5. Run the Application

```bash
python -m streamlit run app.py
```

## Testing

The project includes automated tests to verify data quality validation and business intelligence functionality.

Tests cover dataset integrity, expected defect counts, validation rules, duplicate identifier handling, business insight generation, and reporting functionality.

Run the test suite from the project root directory:

```bash
python -m pytest tests/ -v
```

All 37 automated tests passed during the latest project validation.

## Responsible AI and Data Usage

- The application uses synthetic retail data created for demonstration and testing purposes.
- Business impact assessments represent potential risks, not confirmed financial or operational losses.
- Google Gemini generates explanations based on validated data quality findings.
- AI-generated recommendations support human decision-making and do not automatically modify source data.
- API credentials are stored in a local `.env` file and are not committed to the repository.
- Python and SQL establish the findings; Gemini explains their potential business significance.
