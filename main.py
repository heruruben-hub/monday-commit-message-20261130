#!/usr/bin/env python3
"""Monday Morning Commit Message — make.fun entry.

Writes one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.
"""

import os

ENTRY = "fix: production broke Monday morning because the autoscaler took the weekend off too"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
