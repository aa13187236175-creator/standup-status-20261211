#!/usr/bin/env python3
"""Entry program: writes its text to /output/entry.txt and prints it."""

import os

TEXT = 'Shipped the fix at 3 a.m., now refactoring my own apology; blocked on a human reading the diff I already explained twice.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
