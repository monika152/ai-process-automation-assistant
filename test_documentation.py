from documentation_search import search_official_documentation
from documentation_search import find_documentation_links
from documentation_search import select_relevant_documentation
from documentation_search import (
    find_documentation_links,
    fetch_documentation
)

print("🔎 Testing official documentation retrieval...\n")

results = search_official_documentation()

for tool, data in results.items():

    print(f"\n{'=' * 50}")
    print(f"Tool: {tool}")
    print(f"Source: {data['source']}")
    print(f"{'=' * 50}")

    print(data["content"][:1000])

    print("\n")



print("\n🔎 Testing topic-specific documentation links...\n")

keywords = [
    "cloud flows",
    "desktop flows",
    "licensing",
    "integration",
    "document"
]

sources = {
    "Power Automate": "https://learn.microsoft.com/en-us/power-automate/",
    "UiPath": "https://docs.uipath.com/"
}

for tool, url in sources.items():

    print(f"\n--- {tool} ---")

    links = find_documentation_links(
        url,
        keywords
    )

    if links:
        for link in links:
            print(link)
    else:
        print("No matching documentation links found.")



print("\n🔎 Testing detailed documentation retrieval...\n")

keywords = [
    "cloud flows",
    "licensing",
    "document",
    "integration"
]

sources = {
    "Power Automate": "https://learn.microsoft.com/en-us/power-automate/",
    "UiPath": "https://docs.uipath.com/"
}

for tool, base_url in sources.items():

    print(f"\n--- {tool} ---")

    links = find_documentation_links(
        base_url,
        keywords
    )

    if not links:
        print("No matching pages found.")
        continue

    # Test the first matching page
    url = links[0]

    print(f"Source: {url}\n")

    content = fetch_documentation(url)

    print(content[:1500])

from documentation_search import get_relevant_documentation

print("\n🔎 Testing process-based documentation retrieval...\n")

process_description = """
Our HR department receives employee information
through Outlook emails.

Employees manually enter information into Excel
and an HR management system.

We want to automate employee onboarding,
document processing, and account creation
using Microsoft 365.
"""

results = get_relevant_documentation(
    process_description
)

if results:

    for item in results:

        print(f"\nTool: {item['tool']}")
        print(f"Source: {item['source']}")
        print(f"Content: {item['content'][:500]}")
        print("-" * 50)

else:
    print("No relevant documentation found.")

print("\n🔎 Testing documentation catalog selection...\n")

test_processes = {
    "HR Onboarding": """
        Our HR department receives employee documents
        through Outlook email and manually enters
        information into Excel.

        We want to automate employee onboarding.
    """,

    "Invoice Processing": """
        Our finance department receives PDF invoices
        through email.

        Employees manually extract invoice data
        and enter it into SAP.

        We want OCR and API integration.
    """
}

for process_name, description in test_processes.items():

    print(f"\n--- {process_name} ---")

    results = select_relevant_documentation(
        description
    )

    if results:
        for item in results:
            print(f"Tool: {item['tool']}")
            print(f"Topic: {item['topic']}")
            print(f"Score: {item['score']}")
            print(f"Matched: {item['matched_keywords']}")
            print(f"Source: {item['url']}")
            print("-" * 40)
    else:
        print("No matching documentation found.")