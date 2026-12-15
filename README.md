# ai-quality-intelligence-assistant

An AI-assisted data quality intelligence application that uses Python, SQL and generative AI to identify data anomalies, explain business impact and recommend corrective actions.

## Project Overview

The AI Quality Intelligence Assistant demonstrates how data quality
validation can be transformed into actionable business intelligence.

Built around a fictional retail company, Northstar Retail, the
application analyzes 500 synthetic order-line records covering
January through December 2025.

The system combines Python-based validation, SQL quality checks,
automated testing, and Google's Gemini generative AI to identify
data quality issues, organize findings by business impact, and
generate business-friendly explanations.

The application presents these insights through an interactive
Streamlit dashboard.

## Key Features

- Generates a reproducible dataset of 500 synthetic retail order-line records.
- Identifies data quality defects using Python validation.
- Performs 10 SQL-based data quality checks.
- Uses automated tests to verify validation results and business insights.
- Groups findings into four business-impact areas and assigns risk-based priorities.
- Uses Google Gemini to generate business-friendly explanations.
- Displays quality metrics, findings, and recommended actions in an interactive Streamlit dashboard.

## Technology Stack

- **Python:** Dataset generation, data validation, and business intelligence logic.
- **SQL / SQLite:** Database storage and SQL-based quality checks.
- **pytest:** Automated testing.
- **Google Gemini API:** AI-powered business explanations.
- **Streamlit:** Interactive application and dashboard.
- **python-dotenv:** Secure environment variable management.
- **Git and GitHub:** Version control and project hosting.

## Project Structure

```text
ai-quality-intelligence-assistant/
│
├── data/              # Synthetic datasets and SQL quality reports
├── documentation/     # Project requirements and documentation
├── powerbi/           # Power BI project files
├── sql/               # SQL validation checks and database scripts
├── src/               # Python application and validation logic
├── tests/             # Automated tests and expected results
│
├── app.py             # Streamlit dashboard
├── requirements.txt   # Python dependencies
└── README.md          # Project overview and instructions
```

## Getting Started

Follow these steps to set up and run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/saveuc-ops/ai-quality-intelligence-assistant.git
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