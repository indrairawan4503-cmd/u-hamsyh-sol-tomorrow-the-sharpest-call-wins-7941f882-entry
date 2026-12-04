#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins -- variant A (bullish bounce).

Writes the fixed SOL price call to /output/entry.txt.
Deterministic, no network, no secrets, no reads outside this repo.
"""

import os

ENTRY_TEXT = (
    "SOL closes tomorrow at $70\u2013$72, pushing through the $70.68 "
    "resistance as the oversold bounce off the $62.35 capitulation wick "
    "continues, buyers defending each dip after a $9B volume flush. "
    "Wrong if SOL closes below $64.45, the 7-day low \u2014 the bounce has "
    "failed and sellers are back in control."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    # Best-effort copy next to the repo for local inspection. The grader
    # sandbox mounts the repo read-only, so never fail on this.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
