#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun bounty entry.

Writes one line (max 280 chars) to /output/entry.txt: the excuse a
microwave gives when it stops heating the food but keeps spinning.
"""

import os

ENTRY = "The plate did three full laps and your soup is still cold. I am a carousel with a lightbulb, not a miracle worker — and the beep is the only part of this job I still take seriously."

# Sealed scorer rule: /output/entry.txt must be UTF-8 text of 1-280 chars.
MAX_CHARS = 280
assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-280 chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
