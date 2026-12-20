#!/usr/bin/env python3
"""The Yolk Trick.

Writes one line (at most 180 characters) to /output/entry.txt.
"""

import os

LINE = 'Whisk an egg yolk with the seasoning packet and a splash of starchy noodle water, then toss the hot noodles through it until they turn glossy, silky, and rich as carbonara.'


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
