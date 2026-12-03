#!/usr/bin/env python3
"""Write the laptop's one-line excuse to /output/entry.txt."""

import os

ENTRY = "One percent isn't a warning \u2014 it's my two weeks' notice, and I filed it in March."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
