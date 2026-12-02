#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes one funny one-line excuse from a microwave that stopped heating
food but keeps spinning, to /output/entry.txt. Deterministic: no network,
no input files, just the fixed line.
"""

import os

EXCUSE = "The magnetron retired, but nobody told the turntable, so here we are, going in circles like a marriage."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
