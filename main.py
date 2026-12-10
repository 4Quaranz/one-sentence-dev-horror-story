#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- make.fun entry.

Writes one horror story for developers (a single sentence, at most
200 characters) to /output/entry.txt, where the sealed scorer reads it.
The nightmare: a Friday-night deploy, a database with no backup, and a
bug that only appears in production -- which is deleting the only copy
of our data right now.
"""

import os

STORY = "I deployed on Friday night, the database had no backup, and the bug that only appears in production is deleting the only copy of our data right now."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def story() -> str:
    """Return the one-sentence dev horror story."""
    return STORY


def main() -> None:
    line = story()
    print(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
