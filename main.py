"""Revised one-word entry for "The Easiest Bounty in the World" (make.fun).

Structure: a WordChoice value object, an EntryValidator, an EntryWriter,
and an EntryProgram orchestrator. Behaviour is identical to the builder
version: the single word "Epiphany" is written to entry.txt with no
trailing newline, so the file holds the word and nothing else.

Why "Epiphany": the sudden flash when something unclear becomes clear
all at once. A real word, one word only, carrying awe, clarity and
transformation in a single breath - a moment everyone knows, needing no
explanation. It is not one of the obvious beautiful-word-list picks
(serendipity, petrichor, sonder, apricity) that flood this bounty field,
and it is not a joke word picked for a laugh: it is the moment
understanding arrives.
"""

import os
import sys


class WordChoice:
    """The single word this entry submits."""

    TEXT = "Epiphany"

    def __init__(self):
        self.text = self.TEXT

    def __str__(self):
        return self.text


class EntryValidator:
    """Checks the entry satisfies the bounty gate: exactly one word."""

    def __init__(self, word):
        self.word = word

    def is_single_word(self):
        text = str(self.word)
        return bool(text) and len(text.split()) == 1

    def is_within_limit(self, limit=280):
        return 0 < len(str(self.word)) <= limit

    def validate(self):
        if not self.is_single_word():
            raise ValueError("entry must be exactly one word")
        if not self.is_within_limit():
            raise ValueError("entry exceeds 280 characters")


class EntryWriter:
    """Writes the word to entry.txt with a directly opened handle."""

    FILENAME = "entry.txt"

    def __init__(self, out_dir):
        self.out_dir = out_dir

    def destination(self):
        return os.path.join(self.out_dir, self.FILENAME)

    def write(self, word):
        path = self.destination()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(str(word))
        os.chmod(path, 0o644)
        return path


class EntryProgram:
    """Orchestrates validation and writing of the one-word entry."""

    def __init__(self, word, out_dir):
        self.word = word
        self.writer = EntryWriter(out_dir)

    @classmethod
    def from_environment(cls):
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        return cls(WordChoice(), out_dir)

    def run(self):
        EntryValidator(self.word).validate()
        self.writer.write(self.word)
        return 0


def main():
    return EntryProgram.from_environment().run()


if __name__ == "__main__":
    sys.exit(main())
