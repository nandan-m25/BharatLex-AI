import re


def extract_legal_entities(text):

    entities = []

    patterns = {
        "IPC Sections": r"\b(?:IPC|Indian Penal Code)\s*(?:Section|Sec\.?)?\s*\d+[A-Z]?\b",

        "Constitution Articles": r"\b(?:Article)\s+\d+[A-Z]?\b",

        "NI Act Sections": r"\b(?:NI Act|Negotiable Instruments Act)\s*(?:Section|Sec\.?)?\s*\d+[A-Z]?\b",

        "Legal Sections": r"\bSection\s+\d+[A-Z]?\b"
    }

    for entity_type, pattern in patterns.items():

        matches = re.findall(
            pattern,
            text,
            re.IGNORECASE
        )

        for match in matches:

            entities.append({
                "type": entity_type,
                "value": match
            })

    return entities