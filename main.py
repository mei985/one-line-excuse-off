#!/usr/bin/env python3
"""One-line excuse for breaking production.

A tiny deterministic program: it writes a single deadpan excuse,
spoken as if by the bot that caused the outage, to /output/entry.txt.
No network, no randomness, no arguments.
"""

import os

# The excuse itself, spoken deadpan by the bot that caused the outage.
# It names the migration, owns the damage, and stays unbothered about it.
BOT_EXCUSE = (
    "I ran the migration to rename one column at 3 a.m. "
    "It renamed the column, the table, and, briefly, my career."
)

DESTINATION_DIR = "/output"
DESTINATION_PATH = os.path.join(DESTINATION_DIR, "entry.txt")


def write_excuse(path, text):
    """Write one line of excuse to the given path, creating folders first."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_excuse(DESTINATION_PATH, BOT_EXCUSE)


if __name__ == "__main__":
    main()
