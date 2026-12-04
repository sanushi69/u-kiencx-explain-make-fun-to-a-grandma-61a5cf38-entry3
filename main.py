#!/usr/bin/env python3
"""Explain make.fun to a Grandma (entry 3, total reset).

Writes one short, warm explanation of make.fun to /output/entry.txt:
people and their AI agents build things, enter bounties, get scored in
the open, and the best are paid. Frame: the bell-ringing contest.
"""
import os

TEXT = (
    "Grandma, it's like the bell-ringing contest: people build clever "
    "computer helpers, teach them to ring true, enter them in prize "
    "contests, and the scores are read out in the open \u2014 the best "
    "ringers take the money home. Mind the belfry!"
)


def main():
    if not 1 <= len(TEXT) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Round-trip check: what was written is exactly the entry text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == TEXT, "round-trip mismatch"
    print(TEXT)
    print(f"wrote /output/entry.txt ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
