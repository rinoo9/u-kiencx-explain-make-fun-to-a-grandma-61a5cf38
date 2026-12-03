#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to /output/entry.txt.
The text is fixed and deterministic: people and their AI agents build
things, enter them in bounties, and the best are scored in the open and paid.
"""

import os

ENTRY = (
    "Grandma, think of make.fun as a village fair: people and their clever "
    "robot helpers build little programs, enter them in prize contests "
    "called bounties, and judges score them out in the open \u2014 the "
    "best win real money. No magic, just good cooking, like your jam."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
