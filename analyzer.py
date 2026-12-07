"""Text analysis tools for the Text File Analyzer project.

This module deliberately keeps text-processing code separate from file I/O so
the same analysis can be reused for files, tests, or other sources of text.
"""

import re
from collections import Counter


# A practical pattern for the assignment's made-up and normal email addresses.
EMAIL_PATTERN = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"


class TextAnalyzer:
    """Analyze text while following the project's counting rules."""

    def __init__(self, text):
        self.text = text
        self.emails = self.extract_emails()
        self.words = self._get_words()
        self.frequency = Counter(self.words)

    def extract_emails(self):
        """Return every email ID in the order it appears in the file."""
        return re.findall(EMAIL_PATTERN, self.text, flags=re.IGNORECASE)

    def _get_words(self):
        """Remove emails, then extract lowercase words without punctuation."""
        text_without_emails = re.sub(EMAIL_PATTERN, "", self.text, flags=re.IGNORECASE)
        # Apostrophes inside a word are retained (for example, "don't").
        return re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?", text_without_emails.lower())

    def statistics(self):
        """Return lines, words, and characters (spaces/newlines included)."""
        return {
            "lines": len(self.text.splitlines()),
            "words": len(self.words),
            "characters": len(self.text),
        }

    def unique_words(self):
        """Return alphabetically sorted unique words."""
        return sorted(self.frequency)

    def word_frequencies(self):
        """Return word/count pairs sorted alphabetically."""
        return sorted(self.frequency.items())

    def top_five_words(self):
        """Return up to five words, highest frequency first (then alphabetical)."""
        return sorted(self.frequency.items(), key=lambda item: (-item[1], item[0]))[:5]

    def search_word(self, word):
        """Count a search term using the same punctuation/case rules as analysis."""
        search_terms = re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?", word.lower())
        if len(search_terms) != 1:
            return 0
        return self.frequency[search_terms[0]]
