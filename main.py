#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes a single sentence defending a strange food combination to
/output/entry.txt.

The program is deliberately deterministic: it writes one fixed sentence,
encoded as UTF-8 without a BOM and without a trailing newline, so every
run produces byte-identical output. No network access, no external
dependencies, no input files.
"""

import os

LINE = (
    # One sentence, 141 code points: names the pairing (Hot Cheetos +
    # cottage cheese), gives a concrete reason (the crunch burns, the
    # cream rescues), and ends on a consequence beat (the spoon returns).
    # The em dash is part of the text, not a separator.
    "Hot Cheetos crushed into cottage cheese is a campfire in a snowdrift "
    "— the crunch burns, the cream rescues, and the spoon goes back for more."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
