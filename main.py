#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze (program/v1)."""

import os

LINE = "You've already worked a full shift screaming at a corpse, take five minutes off and I'll pretend you woke me on the first try."


def main() -> None:
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
