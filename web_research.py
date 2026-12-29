from google import genai
from google.genai import types

from config import GEMINI_API_KEY


# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def research_automation_tools(process_description):
    """
    Research automation technologies using Gemini
    with Google Search grounding.
    """

    if not process_description.strip():
        raise ValueError("Please provide a process description.")

    prompt = f"""
    You are a Senior Business Process Automation Consultant.

    Your task is to research and recommend the most
    suitable automation technologies for a business process.

    BUSINESS PROCESS:
    {process_description}

    AVAILABLE TECHNOLOGIES TO CONSIDER:

    RPA:
    - UiPath
    - Automation Anywhere
    - SS&C Blue Prism

    Low-code and no-code automation:
    - Microsoft Power Automate
    - Make.com
    - Zapier

    Workflow orchestration:
    - n8n
    - Activepieces
    - Camunda

    Custom automation:
    - Python
    - REST APIs
    - Webhooks

    AI and document processing:
    - Google Gemini
    - OpenAI
    - Azure AI Document Intelligence
    - Google Document AI

    RESEARCH INSTRUCTIONS:

    1. Analyze the process requirements.

    2. Identify automation opportunities.

    3. Select only the 3 to 5 most suitable
       technologies for this specific process.

    4. Research their capabilities using web search.

    5. Compare:
       - Integration capabilities
       - API availability
       - Desktop automation requirements
       - Document processing capabilities
       - Implementation effort
       - Maintenance complexity
       - Licensing considerations
       - Data privacy and security

    6. Recommend ONE primary automation solution.

    7. Explain why this solution is the best fit.

    8. Suggest alternative solutions.

    9. If appropriate, recommend a hybrid architecture
       combining multiple technologies.

    10. Provide a high-level implementation workflow.

    OFFICIAL DOCUMENTATION SOURCES:

    Prioritize:
    - https://learn.microsoft.com/
    - https://docs.uipath.com/
    - https://help.make.com/
    - https://help.zapier.com/
    - https://docs.n8n.io/
    - https://www.activepieces.com/docs
    - https://docs.camunda.io/
    - https://docs.automationanywhere.com/

    OUTPUT FORMAT:

    1. Process Requirements
    2. Automation Opportunities
    3. Technology Comparison
    4. Primary Recommended Tool
    5. Recommendation Justification
    6. Alternative Tools
    7. Suggested Implementation Workflow
    8. Risks and Limitations
    9. Sources

    IMPORTANT RULES:

    - Be vendor-neutral.
    - Do not automatically recommend UiPath or Power Automate.
    - Do not invent integrations or capabilities.
    - Do not invent licensing costs.
    - Prefer official documentation.
    - Include source URLs for important claims.
    - Clearly identify assumptions.
    - If information is missing, explain what must
      be verified before implementation.
    - Recommendations must be practical and realistic.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2
        )
    )

    if not response.text:
        raise ValueError(
            "Gemini returned an empty research response."
        )

    return response.text


# =====================================================
# TEST WEB RESEARCH
# =====================================================

if __name__ == "__main__":

    example_process = """
    Employees receive invoices by email,
    extract information from PDF attachments,
    enter invoice details into SAP,
    and forward documents to accounting.
    """

    print("Researching automation technologies...\n")

    result = research_automation_tools(example_process)

    print(result)