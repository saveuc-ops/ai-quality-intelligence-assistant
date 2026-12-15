# Uses Gemini AI to explain validated data quality findings in business-friendly language.

import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables from the project's .env file.
load_dotenv()

# Retrieve the Gemini API key securely.
API_KEY = os.getenv("GEMINI_API_KEY")

# Define the Gemini model.
MODEL_NAME = "gemini-3.1-flash-lite"
# Confirm that the Gemini API key is available.
if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY was not found. Check that your .env file exists "
        "and contains the API key."
    )
# Configure the Gemini client.
client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(timeout=120000)
)


def explain_business_insights(insights):
    """Use Gemini to explain validated findings in business-friendly language."""

    # Convert the validated insights into JSON for Gemini.
    insights_json = json.dumps(insights, indent=2)

    # Give Gemini clear instructions about how to explain the findings.
    prompt = f"""
    You are a business data quality analyst.

    Explain the following validated data quality insights
    in clear, professional language for business stakeholders.

    Important rules:
    - Treat the supplied JSON as the only source of truth.
    - Do not change or recalculate finding counts or priorities.
    - Do not invent causes, financial losses, or business outcomes.
    - Describe business impacts as potential risks, not proven results.
    - Explain why each issue matters to the business.
    - Use the recommended actions provided.
    - Do not modify the original data.

    Organize your response by business area.
    Use concise headings and clear explanations.

    Validated business insights:
    {insights_json}
    """

    # Send the request to Gemini.
    response = client.interactions.create(
        model=MODEL_NAME,
        input=prompt
    )

    # Return Gemini's explanation.
    return response.output_text