#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one horror story for developers, 200 characters or fewer,
in a single sentence, to /output/entry.txt.
"""

import os

ENTRY = (
    "The database died on a Friday night, and the backup we had trusted "
    "for three years was an empty folder with a single file inside: "
    "a README that said 'TODO: implement backups'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
