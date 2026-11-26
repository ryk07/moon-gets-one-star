#!/usr/bin/env python3
"""The Moon Gets One Star - entry program.

Writes one original one-star review of the Moon (at most 120
characters) to /output/entry.txt and prints it to stdout.
Standard library only; no network, no environment reads, no
working-directory assumptions: every path is absolute.
"""

import os

MAX_CHARS = 120

LINE = (
    "One star. It follows me home each night, never says a word, "
    "and runs the ocean like it pays rent. Worst landlord ever."
)


def main() -> None:
    # One line, no trailing spaces, exactly one trailing newline.
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry line must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no leading/trailing or double spaces")
    if not text.startswith("One star"):
        raise ValueError("entry must read like a one-star review")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
