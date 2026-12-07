#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — final-round entry.

Writes one line: the worst sentence ever written in a code review.
"""

import os

ENTRY = "Approved \u2014 I stopped reading at line 4 and the rest looked too confident to question."

# Deterministic output: same bytes on every run, no randomness or time input.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
