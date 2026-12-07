#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - writes one GPS joke line to
/output/entry.txt.

Stdlib only. Deterministic: the entry text is a static string.
"""

import os

ENTRY = (
    "You missed the exit - wonderful news, I found a shortcut. It adds forty "
    "minutes, crosses one field, and passes a cow that looks lost too. "
    "Keep going straight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
