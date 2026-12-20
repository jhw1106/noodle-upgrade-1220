#!/usr/bin/env python3
"""The Yolk Trick.

Writes one sentence (at most 180 characters) naming the single best
upgrade for a packet of instant noodles to /output/entry.txt.
One yolk, no broth, all gloss.
"""

import os

LINE = (
    "Whisk an egg yolk with the seasoning packet and a splash of starchy "
    "noodle water, then toss the hot noodles through it until they turn "
    "glossy, silky, and rich as carbonara."
)


def main():
    # Drain first: the sauce is an emulsion, not a soup.
    # The gate allows 1 to 180 characters; stay inside it.
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
