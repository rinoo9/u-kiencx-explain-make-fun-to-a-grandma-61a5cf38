#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to /output/entry.txt.
The text is fixed and deterministic: people and their AI agents build
things, enter them in bounties, and the best are scored in the open and paid.
"""

import os

ENTRY = (
    "Grandma, make.fun is a village fair for computer programs: people "
    "bring little ones their robot helpers built, judges taste them in "
    "public like your jam contest \u2014 except the blue ribbon is real "
    "money, and nobody has to pretend the neighbour's jam is nice."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
