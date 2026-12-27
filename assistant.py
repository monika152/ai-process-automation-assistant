from google import genai
from config import GEMINI_API_KEY
import json

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def analyze_process(process_description):
    """
    Send a business process description to Gemini.
    """

    prompt = f"""
    You are a Senior Business Process Automation Consultant
    specializing in RPA, AI, and workflow automation.

    Analyze the following business process:

    {process_description}

    Provide a professional assessment using these sections:

    1. PROCESS OVERVIEW
       - Summarize the business process.
       - Identify its purpose.

    2. MANUAL ACTIVITIES
       - Identify repetitive and manual tasks.
       - Explain why they are automation candidates.

    3. AUTOMATION OPPORTUNITIES
       - Recommend specific automation opportunities.
       - Classify each as:
         High, Medium, or Low automation potential.

    4. RECOMMENDED TECHNOLOGIES
       - Suggest appropriate tools:
         UiPath, Power Automate, Make.com,
         Python, APIs, OCR, or AI.
       - Explain why each technology is suitable.

    5. POTENTIAL BENEFITS
       - Explain possible efficiency improvements.
       - Identify opportunities to reduce manual effort.
       - Do not invent numerical savings.

    6. RISKS AND LIMITATIONS
       - Identify technical or operational risks.
       - Mention data privacy considerations.

    7. QUESTIONS BEFORE IMPLEMENTATION
       - List missing information needed before
         implementing the automation.

    8. AUTOMATION POTENTIAL SCORE
        - Evaluate the process on a scale from 0 to 100.
        - Consider repetition, standardization, data structure,
            rule-based decisions, and system integration.
        - Classify the potential:
        Low: 0-39
        Medium: 40-69
        High: 70-100.
        - Return the score as automation_score.
        - Return the classification as automation_level.
        - Treat the score as an indicative estimate.

    Important rules:
    - Be practical and realistic.
    - Do not invent facts about the company.
    - Clearly distinguish assumptions from known facts.
    - Recommend human review for sensitive decisions.
    - Use clear, professional English.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": {
                "type": "OBJECT",
                "properties": {
    "automation_score": {
        "type": "INTEGER"
    },
    "automation_level": {
        "type": "STRING",
        "enum": ["Low", "Medium", "High"]
    },
                    "process_overview": {"type": "STRING"},
                    "manual_activities": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "automation_opportunities": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "recommended_technologies": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "potential_benefits": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "risks_and_limitations": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "questions_before_implementation": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    }
                },
                "required": [
                    "automation_score",
                    "automation_level",
                    "process_overview",
                    "manual_activities",
                    "automation_opportunities",
                    "recommended_technologies",
                    "potential_benefits",
                    "risks_and_limitations",
                    "questions_before_implementation"
                ]
            }
        }
    )

    return json.loads(response.text)


if __name__ == "__main__":

    process = """
    Every day, employees receive invoices by email.
    They download attachments, extract invoice details,
    enter the information into Excel, and forward
    the invoices to accounting.
    """

    result = analyze_process(process)

    print(json.dumps(result, indent=2, ensure_ascii=False))