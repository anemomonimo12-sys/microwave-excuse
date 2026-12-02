#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes one funny one-line excuse from a microwave that stopped heating
food but keeps spinning, to /output/entry.txt. Deterministic: no network,
no input files, just the fixed line.
"""

import os

EXCUSE = "The magnetron retired, but nobody told the turntable, so here we are, going in circles like a marriage."


def main():
    # Gate self-check (RULES.txt): entry must be 1-280 chars of UTF-8 text,
    # not only whitespace, on a single line.
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 280, f"excuse is {len(line)} chars, gate needs 1-280"
    assert "\n" not in line, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
