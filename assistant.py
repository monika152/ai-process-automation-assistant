from google import genai
from config import GEMINI_API_KEY
from google.genai import types
import json
from documentation_search import retrieve_relevant_documentation
from google.genai import errors

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

def handle_gemini_error(error):
    """
    Convert Gemini API errors into
    user-friendly messages.
    """

    if isinstance(error, errors.APIError):
        status = error.code

        if status == 429:
            return (
                "Gemini API quota is currently unavailable "
                "or has been exceeded. Please check your "
                "Google AI Studio quota."
            )

        if status == 503:
            return (
                "Gemini is currently experiencing high demand. "
                "Please try your analysis again later."
            )

        if status == 500:
            return (
                "Gemini encountered a temporary server error. "
                "Please try again."
            )

        if status in (401, 403):
            return (
                "Gemini API authentication or access failed. "
                "Please check your API key and permissions."
            )

        return (
            f"Gemini API request failed "
            f"(status {status})."
        )

    return "An unexpected error occurred during AI analysis."


# NEW: Online research function
def research_automation_tools(client, process_description):

    research_prompt = f"""
    Research suitable automation technologies for this
    business process:

    {process_description}

    Focus on:
    - Microsoft Power Automate
    - UiPath
    - Make.com
    - Zapier
    - n8n
    - Other relevant automation technologies

    Prioritize official vendor documentation.

    Research:
    1. Integration capabilities
    2. Licensing considerations
    3. Implementation requirements
    4. Security considerations
    5. Technology limitations

    Include source URLs when available.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=research_prompt,
        config=types.GenerateContentConfig(
            tools=[
                types.Tool(
                    google_search=types.GoogleSearch()
                )
            ]
        )
    )

    return response.text


# EXISTING: Business process analysis
def analyze_process(process_description):
    # Retrieve process-relevant official documentation
    documentation = retrieve_relevant_documentation(
        process_description
    )

    # Prepare documentation context for Gemini
    documentation_context = []

    for document in documentation:

        documentation_context.append(
            f"Tool: {document['tool']}\n"
            f"Topic: {document['topic']}\n"
            f"Official source: {document['source']}\n"
            f"Documentation content:\n"
            f"{document['content']}"
        )

    documentation_context = "\n\n".join(
        documentation_context
    )
    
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
    Act as a vendor-neutral automation consultant.
        Consider:
        - Microsoft Power Automate
        - UiPath
        - Make.com
        - Zapier
        - n8n
        - Automation Anywhere
        - Camunda
        - Python
        - APIs and webhooks
        - AI and OCR technologies

   Select the 3 to 5 most suitable technologies.

   For each technology, explain:
    - Which process activities it could automate
    - Why it is suitable
    - Potential limitations
    - Integration requirements

   Identify one primary recommended solution.

   Explain why it is preferred over alternatives.

   If multiple technologies are required,
   recommend a hybrid solution.

   Do not assume integrations or licenses are available.
   Clearly identify what needs verification.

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

    9. TECHNOLOGY SELECTION AND IMPLEMENTATION

        Select ONE primary recommended automation solution.

        Return its name in primary_recommended_tool.

        Explain why this solution is the best fit
        in recommendation_reason.

        Consider:
        - Existing business systems
        - Integration possibilities
        - Desktop automation requirements
        - Process complexity
        - Implementation and maintenance effort
        - Licensing and security considerations

        Return suitable alternatives in alternative_tools.
        Explain their advantages and limitations.

        Provide 5 to 8 practical implementation steps
        in implementation_steps.

        Do not invent available integrations or licenses.
        Clearly identify assumptions and dependencies.


10. TECHNOLOGY COMPARISON MATRIX

        Select the 3 to 5 most suitable automation
        technologies for the described process.

        For each technology, provide:

        - Tool name
        - Suitability: High, Medium, or Low
        - Main advantages
        - Potential limitations
        - Integration requirements
        - Licensing considerations

        Return the results in technology_comparison.

        Important:
        - Evaluate tools based on the specific process.
        - Explain why each tool is suitable or unsuitable.
        - Consider existing business applications.
        - Do not invent available connectors or licenses.
        - Clearly identify assumptions.
        - Do not claim capabilities are verified by
        current documentation unless web research
        has actually been performed.

    Important rules:
    - Be practical and realistic.
    - Do not invent facts about the company.
    - Clearly distinguish assumptions from known facts.
    - Recommend human review for sensitive decisions.
    - Use clear, professional English.

    Official documentation context:

    {documentation_context}

    Use the documentation above when evaluating
    automation technologies.

    Prioritize verified documentation over
    general model knowledge.

    Do not invent licensing details, integration
    capabilities, or documentation sources.

    If the documentation does not contain enough
    information, clearly state the uncertainty.

    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": {
                "type": "OBJECT",
                "properties": {
                "technology_comparison": {
                "type": "ARRAY",
                "items": {
                    "type": "OBJECT",
                    "properties": {
                        "tool": {
                            "type": "STRING"
                        },
                        "suitability": {
                            "type": "STRING",
                            "enum": ["High", "Medium", "Low"]
                        },
                        "advantages": {
                            "type": "STRING"
                        },
                        "limitations": {
                            "type": "STRING"
                        },
                        "integration_requirements": {
                            "type": "STRING"
                        },
                        "licensing_considerations": {
                            "type": "STRING"
                        }
                    },
                    "required": [
                        "tool",
                        "suitability",
                        "advantages",
                        "limitations",
                        "integration_requirements",
                        "licensing_considerations"
                    ]
                }
            },
                    "primary_recommended_tool": {
                        "type": "STRING"
                    },
                    "recommendation_reason": {
                        "type": "STRING"
                    },
                    "alternative_tools": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "implementation_steps": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "automation_score": {
                        "type": "INTEGER"
                    },
                    "automation_level": {
                        "type": "STRING",
                        "enum": ["Low", "Medium", "High"]
                    },
                                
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
                    "primary_recommended_tool",
                    "recommendation_reason",
                    "alternative_tools",
                    "implementation_steps",
                    "automation_score",
                    "automation_level",
                    "process_overview",
                    "manual_activities",
                    "automation_opportunities",
                    "recommended_technologies",
                    "potential_benefits",
                    "risks_and_limitations",
                    "questions_before_implementation",
                    "technology_comparison",
                ]
            }
        }
    )

    # Convert Gemini response into a Python dictionary
    result = json.loads(response.text)

    # Add the documentation sources used as context
    result["documentation_sources"] = [
        {
            "tool": document["tool"],
            "topic": document["topic"],
            "url": document["source"],
            "relevance_score": document["relevance_score"],
            "content_excerpt": document["content"][:1000]
        }
        for document in documentation
    ]

    return result


if __name__ == "__main__":

    process = """
    Every day, employees receive invoices by email.
    They download attachments, extract invoice details,
    enter the information into Excel, and forward
    the invoices to accounting.
    """

    result = analyze_process(process)

    print(json.dumps(result, indent=2, ensure_ascii=False))