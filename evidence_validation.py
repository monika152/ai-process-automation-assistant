def match_technology_sources(technology, documentation_sources):
    """
    Find retrieved documentation sources
    associated with an automation technology.

    This is source matching, not claim verification.
    """

    technology_name = technology.lower().strip()

    matches = []

    for source in documentation_sources:

        source_tool = source.get("tool", "").lower().strip()

        if (
            technology_name in source_tool
            or source_tool in technology_name
        ) and source_tool:

            matches.append({
                "topic": source.get("topic", ""),
                "url": source.get("url", ""),
                "excerpt": source.get("content_excerpt", ""),
                "verification_status": "Not verified"
            })

    return matches