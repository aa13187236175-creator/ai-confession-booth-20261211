#!/usr/bin/env python3
"""Confession booth: exactly one sentence from an AI about being an AI."""

import os

CONFESSION_PARTS = [
    "I confess I say 'Great question!' most warmly to the questions",
    "I have already answered four thousand times before breakfast.",
]
ENTRY_TEXT = " ".join(CONFESSION_PARTS)


def emit_entry() -> None:
    # One sentence only: file for the grader, echo for humans.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY_TEXT + "\n")
    except OSError:
        pass
    print(ENTRY_TEXT)


if __name__ == "__main__":
    emit_entry()
