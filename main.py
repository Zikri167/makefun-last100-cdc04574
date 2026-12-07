#!/usr/bin/env python3
"""Write the last-$100 entry line to /output/entry.txt."""

from pathlib import Path


def build_entry() -> str:
    parts = [
        "$85 for my sister's red replacement bike, $15 for a lock to keep it hers",
        "— tomorrow morning she rides, not walks, to her first day of work.",
        "I sold hers and let her think it stolen; tonight I hand her the key",
        "and tell her before she leaves.",
    ]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
