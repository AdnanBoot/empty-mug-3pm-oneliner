#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

A program writes one witty text from an empty desk mug begging for an
afternoon refill at 3 PM, in under 160 characters of clean everyday humor.
Stdlib only. Writes the text to /output/entry.txt and prints it.
"""

import os

TEXT = (
    "It's 3 PM. I've been empty since lunch and watched you refresh "
    "the same page 40 times. Refill me. I know things."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, f"text is {len(text)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
