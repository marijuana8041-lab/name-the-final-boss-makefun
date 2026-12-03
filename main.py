#!/usr/bin/env python3
"""Entry for make.fun: Name the Final Boss.

Writes our epic name for a video game's final boss to /output/entry.txt.
Standard library only, fully deterministic: the same name is produced
on every run, with no randomness or I/O beyond the output file itself.
"""

import os

ENTRY = "Vexhar, the Accountant of the Apocalypse"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
