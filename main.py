#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

Deterministic, standard library only: the sentence is a fixed constant, so
every run produces byte-identical output.
"""

import os

SENTENCE = (
    "You look like someone who still waves at dogs, "
    "and I hope today waves right back at you."
)


def main() -> None:
    """Write the sentence to /output/entry.txt (UTF-8, no trailing newline)."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
