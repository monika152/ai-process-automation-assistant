from assistant import client, research_automation_tools

process_description = """
Our company uses Microsoft 365.
Employees manually process customer orders
received through Outlook emails.

We want to automate order processing.
"""

try:
    print("Testing Gemini Google Search...\n")

    result = research_automation_tools(
        client,
        process_description
    )

    print("SEARCH RESULTS:\n")
    print(result)

except Exception as e:
    print(f"Search failed: {e}")