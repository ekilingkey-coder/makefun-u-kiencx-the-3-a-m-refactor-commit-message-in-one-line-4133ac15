#!/usr/bin/env python3
"""Write the one-line commit message to /output/entry.txt, deterministically."""

from pathlib import Path

ENTRY = "Added a migration that renames every 'temp' table to 'final' — production now has 400 tables called final and everything still works."


def write_entry() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()