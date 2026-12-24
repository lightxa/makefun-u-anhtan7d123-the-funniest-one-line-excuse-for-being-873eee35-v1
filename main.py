#!/usr/bin/env python3
"""Print one original excuse for being late to work."""

import os

LINE = (
    "Sorry, the badge scanner rejected me, so security made me prove I work "
    "here by identifying the fridge yogurt nobody will claim."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
