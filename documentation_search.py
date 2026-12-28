import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from documentation_catalog import DOCUMENTATION_CATALOG

# Official documentation sources
DOCUMENTATION_SOURCES = {
    "Power Automate": (
        "https://learn.microsoft.com/en-us/power-automate/"
    ),
    "UiPath": (
        "https://docs.uipath.com/"
    )
}


def fetch_documentation(url):
    """
    Retrieve readable text from an official
    documentation webpage.
    """

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Remove unnecessary webpage elements
        for element in soup(
            ["script", "style", "nav", "footer", "header"]
        ):
            element.decompose()

        
        # Prefer the actual documentation article
        main_content = (
            soup.select_one("article")
            or soup.select_one("[role='main']")
            or soup.select_one("main")
            or soup
        )

        # Remove navigation and unnecessary elements
        for element in main_content.select(
                "nav, footer, header, aside, "
                "script, style, button, "
                "[role='navigation']"
            ):
            element.decompose()

        
        # Extract meaningful paragraphs
        paragraphs = []

        # Extract paragraphs first to reduce navigation noise
        for element in main_content.find_all("p"):

            paragraph = element.get_text(
                separator=" ",
                strip=True
            )

            # Skip short navigation items
            if len(paragraph) < 80:
                continue

                            # Skip authorization and navigation messages
            unwanted_phrases = [
                "access to this page requires authorization",
                "you can try signing in",
                "you can try changing directories",
                "table of contents",
                "exit editor mode"
            ]

            if any(
                phrase in paragraph.lower()
                for phrase in unwanted_phrases
            ):
                continue

            paragraphs.append(paragraph)

        # Remove duplicate paragraphs
        unique_paragraphs = list(
            dict.fromkeys(paragraphs)
        )

        text = "\n\n".join(unique_paragraphs)

        return text[:5000]

    except requests.RequestException as error:
        return f"Documentation retrieval failed: {error}"


def search_official_documentation():

    results = {}

    for tool, url in DOCUMENTATION_SOURCES.items():

        results[tool] = {
            "source": url,
            "content": fetch_documentation(url)
        }

    return results

def find_relevant_content(documentation_text, keywords):
    """
    Find documentation sentences containing
    relevant keywords.
    """

    import re

    sentences = re.split(
        r'(?<=[.!?])\s+',
        documentation_text
    )

    relevant_sentences = []

    for sentence in sentences:

        if any(
            keyword.lower() in sentence.lower()
            for keyword in keywords
        ):
            relevant_sentences.append(sentence)

    return " ".join(relevant_sentences[:10])

def find_documentation_links(base_url, keywords):
    """
    Find relevant documentation links
    from an official documentation page.
    """

    try:
        response = requests.get(
            base_url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        relevant_links = []
        base_domain = urlparse(base_url).netloc

        for link in soup.find_all("a", href=True):

            title = link.get_text(" ", strip=True)
            url = urljoin(base_url, link["href"])

            if urlparse(url).netloc != base_domain:
                continue

            if any(
                keyword.lower() in title.lower()
                for keyword in keywords
            ):
                if url not in relevant_links:
                    relevant_links.append(url)

        return relevant_links[:5]

    except requests.RequestException as error:
        print(f"Documentation link search failed: {error}")
        return []

def get_relevant_documentation(
    process_description,
    max_pages_per_tool=3
):
    """
    Retrieve documentation pages relevant
    to a business process.
    """

    stop_words = {
        "about", "after", "before", "company",
        "department", "employees", "employee",
        "information", "manually", "manual",
        "microsoft", "using", "through",
        "system", "systems", "process",
        "processing", "automate", "automation",
        "receive", "receives", "want",
        "would", "could", "should",
        "their", "there", "these",
        "those", "where", "which"
    }

    keywords = [
        word.strip(".,!?;:").lower()
        for word in process_description.split()
        if (
            len(word.strip(".,!?;:")) >= 5
            and word.strip(".,!?;:").lower()
            not in stop_words
        )
    ]

    results = []

    for tool, base_url in DOCUMENTATION_SOURCES.items():

        links = find_documentation_links(
            base_url,
            keywords
        )

        # Rank documentation links by keyword relevance
        def relevance_score(url):

            url_text = url.lower().replace("-", " ").replace("/", " ")

            return sum(
                1
                for keyword in keywords
                if keyword in url_text
            )

        links = sorted(
            links,
            key=relevance_score,
            reverse=True
        )

        for url in links[:max_pages_per_tool]:

            content = fetch_documentation(url)

            if content.startswith(
                "Documentation retrieval failed:"
            ):
                continue

            results.append({
                "tool": tool,
                "source": url,
                "content": content[:3000]
            })

    return results

def select_relevant_documentation(process_description, max_results=4):
    """
    Select official documentation sources based on
    keywords in the business process description.
    """

    process_text = process_description.lower()

    scored_documents = []

    for document in DOCUMENTATION_CATALOG:

        matched_keywords = [
            keyword
            for keyword in document["keywords"]
            if keyword.lower() in process_text
        ]

        if matched_keywords:
            scored_documents.append({
                "tool": document["tool"],
                "topic": document["topic"],
                "url": document["url"],
                "score": len(matched_keywords),
                "matched_keywords": matched_keywords
            })

    scored_documents.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return scored_documents[:max_results]

def retrieve_relevant_documentation(
    process_description,
    max_results=4
):
    """
    Select relevant official documentation
    and retrieve its actual content.
    """

    selected_documents = select_relevant_documentation(
        process_description,
        max_results=max_results
    )

    retrieved_documents = []

    for document in selected_documents:

        content = fetch_documentation(
            document["url"]
        )

        if content.startswith(
            "Documentation retrieval failed:"
        ):
            continue

        if not content.strip():
            continue

        retrieved_documents.append({
            "tool": document["tool"],
            "topic": document["topic"],
            "source": document["url"],
            "content": content[:3000],
            "relevance_score": document["score"]
        })

    return retrieved_documents
