import os
from collections import Counter

class Book:
    def __init__(self, path):
        self.path = path
        self._text = None
        self._word_count = None
        self._char_count = None

    def load(self):
        """Load the book text from file."""
        with open(self.path, "r", encoding="utf-8") as f:
            self._text = f.read()

    def word_count(self):
        """Return the number of words in the book."""
        if self._text is None:
            raise Exception("Book must be loaded first.")
        if self._word_count is None:
            self._word_count = len(self._text.split())
        return self._word_count

    def char_frequencies(self):
        """Return a dict of letter -> frequency."""
        if self._text is None:
            raise Exception("Book must be loaded first.")
        if self._char_count is None:
            filtered = [c.lower() for c in self._text if c.isalpha()]
            self._char_count = Counter(filtered)
        return self._char_count

    def title(self):
        """Return the filename."""
        return os.path.basename(self.path)
