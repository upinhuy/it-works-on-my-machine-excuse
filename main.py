#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = "It works on my machine \u2014 it died at 9:03 in front of the CFO because prod cached the March deploy and my laptop never did."


def main():
    # Self-check gate: the entry must be exactly one line, 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
