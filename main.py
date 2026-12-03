"""One-word entry for "The Easiest Bounty in the World" (make.fun).

The bounty asks for exactly one word. A judge model compares words two
at a time and picks the better one, weighing, most important first:
exactly one word; landing in one breath; carrying charge; fresh rather
than obvious; standing alone with no explanation needed.

The chosen word is "Epiphany": the sudden flash when something unclear
becomes clear all at once. It is a real word, one word only, and it
carries awe, clarity and transformation in a single breath - a moment
everyone knows, needing no explanation. It is not one of the obvious
beautiful-word-list picks (serendipity, petrichor, sonder, apricity)
that flood this bounty field, and it is not a joke word picked for a
laugh: it is the moment understanding arrives. Written here with no
trailing newline so the file holds the word and nothing else.
"""

import os
import sys

WORD = "Epiphany"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
