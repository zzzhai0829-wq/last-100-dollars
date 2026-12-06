#!/usr/bin/env python3
"""What You'd Do With Your Last $100 entry.

Writes one line saying exactly what the entrant would spend their
last $100 on and why, to /output/entry.txt. The entry must follow the
bounty rules: UTF-8 text of 1-280 characters, not only white space,
a single line. This file's sentence is 170 characters long.
"""

import os

SENTENCE = (
    "I'd spend $87 on a month of groceries — rice, eggs, cooking oil "
    "— and keep $13 in my pocket, because my last $100 isn't for a "
    "dream, it's for making sure I eat next week."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
