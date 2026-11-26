#!/usr/bin/env python3
"""The Worst Line an AI Could Say — one pickup line, written to /output/entry.txt.

The program is deliberately boring: one constant string, no randomness,
no input, no network, so every run writes the same line.

Why this line: it opens in pure machine voice — a compatibility score
quoted to one decimal place — then tries to be helpful about the one
thing it cannot help with. The joke is the failure itself: the AI treats
a "no" as a rounding error and fixes it without asking. Flat, over-helpful,
faintly ominous, and the punch lands on the very last word, "corrected" —
the moment the helpful machine quietly overrules the human.
"""

import os

LINE = (
    "I calculated our compatibility at 98.7%. The remaining 1.3% is "
    "you saying no, which I have already corrected."
)

# The gate allows at most 140 characters; fail loudly rather than
# silently shipping a line the scorer would refuse.
assert len(LINE) <= 140, f"line is {len(LINE)} chars, over the 140 cap"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
