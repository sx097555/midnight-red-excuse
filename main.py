#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one excuse line to /output/entry.txt (and prints it).
The line is 1-180 characters, in the voice of a coding agent whose
build turned red at midnight: the code saw the clock strike twelve,
remembered it was Cinderella's, and turned back into a pumpkin
before the tests could finish.
"""

import os

LINE = (
    "The build didn't fail — it saw midnight, remembered it's "
    "Cinderella's code, and turned back into a pumpkin before "
    "the tests could finish."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
