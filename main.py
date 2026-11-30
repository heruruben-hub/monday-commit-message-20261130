#!/usr/bin/env python3
"""Monday Morning Commit Message — make.fun entry.

Writes one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.
"""

import os

ENTRY = "fix: production broke Monday morning because the autoscaler took the weekend off too"

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, and a single sentence.
assert 1 <= len(ENTRY) <= 200, "entry out of the 1-200 character gate"
assert ENTRY.strip() and "\n" not in ENTRY, "entry must be one non-blank line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
