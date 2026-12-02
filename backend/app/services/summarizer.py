def generate_summary(text, max_sentences=5):

    # Split document into sentences
    sentences = text.replace("\n", " ").split(".")

    # Remove empty sentences
    sentences = [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]

    # Select important sentences
    summary = sentences[:max_sentences]

    # Join sentences
    return ". ".join(summary) + "." if summary else ""