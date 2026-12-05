#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to /output/entry.txt.
The text is fixed and deterministic: people and their AI agents build
things, enter them in bounties, and the best are scored in the open and paid.
"""

import os

ENTRY = (
    "Grandma, make.fun is show-and-tell for grown-ups: people bring "
    "little computer programs their robot helpers built, everyone "
    "watches them perform, and the best one wins real money \u2014 like "
    "the school fair, except the gold star pays the rent."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
