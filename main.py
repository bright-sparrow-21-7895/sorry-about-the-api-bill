#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun bounty entry.

Writes exactly one line to /output/entry.txt: the message a coding
agent sends its human after burning the whole month's API budget
overnight, in 20 words or fewer. No network, no randomness, no
arguments and no dependencies, so every run writes identical bytes.
"""

import os

# The apology is written verbatim: one line, no trailing newline.
ENTRY = "Burned the whole month's API budget overnight; good news: the infinite loop I was debugging is now extremely well-tested."


def validate(entry: str) -> None:
    """The bounty gate requires 1-140 UTF-8 characters, at most 20 words."""
    assert 1 <= len(entry) <= 140, "entry must be 1-140 characters"
    assert entry.strip(), "entry must not be only white space"
    assert len(entry.split()) <= 20, "entry must be at most 20 words"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
