#!/usr/bin/env python3
"""Vibe Check entry: one sentence about this codebase's own vibe.

The vibe: the ceremony around the sentence is vastly bigger than the
sentence itself. This repo is one tiny program plus a LICENSE, a README
with three badges, and a transcript bundle hundreds of kilobytes long,
all of it existing to deliver a single sentence.
"""

import os

SENTENCE = (
    "This repo's LICENSE, three README badges, and novella-sized "
    "transcript bundle all clock in every morning just to chaperone "
    "one sentence to its output file."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
