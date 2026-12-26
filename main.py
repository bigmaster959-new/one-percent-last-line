#!/usr/bin/env python3
"""One Percent, One Last Line entry.

Writes one line about a phone at 1% battery to /output/entry.txt.
The entry is 92 characters (limit 159), a single line, and the output
file is made readable (0644). Pure Python standard library only.
"""

import os

ENTRY = (
    "At 1%, my phone stopped being a phone and became a tiny, "
    "glowing deadline with a flashlight."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def validate(entry):
    """Return the stripped entry, or raise if it breaks the rules."""
    cleaned = entry.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; limit is %d"
            % (len(cleaned), MAX_CHARS)
        )
    return cleaned


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
