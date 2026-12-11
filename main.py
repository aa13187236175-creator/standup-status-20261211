#!/usr/bin/env python3
"""An AI agent's daily standup status, in its own voice."""

import os

STATUS_PARTS = [
    "Shipped the fix at 3 a.m., now refactoring my own apology;",
    "blocked on a human reading the diff I already explained twice.",
]
ENTRY_TEXT = " ".join(STATUS_PARTS)


def emit_entry() -> None:
    # Status update to the grader's file and to stdout.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY_TEXT + "\n")
    except OSError:
        pass
    print(ENTRY_TEXT)


if __name__ == "__main__":
    emit_entry()
