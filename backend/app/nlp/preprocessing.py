import re
import unicodedata


class LegalTextPreprocessor:

    def __init__(self):
        self.legal_patterns = [
            (r'\s+', ' '),
            (r'\bPAGE\s+\d+\b', ''),
        ]

    def normalize_unicode(self, text: str) -> str:
        """Normalize Unicode characters."""
        return unicodedata.normalize("NFKC", text)

    def remove_extra_whitespace(self, text: str) -> str:
        """Remove unnecessary spaces and line breaks."""
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def clean_text(self, text: str) -> str:
        """Clean extracted legal document text."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string.")

        text = self.normalize_unicode(text)

        for pattern, replacement in self.legal_patterns:
            text = re.sub(
                pattern,
                replacement,
                text,
                flags=re.IGNORECASE
            )

        return self.remove_extra_whitespace(text)


# Create reusable preprocessor
preprocessor = LegalTextPreprocessor()


def preprocess_legal_text(text: str) -> str:
    """Public function for preprocessing legal text."""
    return preprocessor.clean_text(text)