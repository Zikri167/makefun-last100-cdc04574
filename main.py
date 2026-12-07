#!/usr/bin/env python3
"""Write the last-$100 entry line to /output/entry.txt."""

from pathlib import Path


def build_entry() -> str:
    parts = [
        "Last $100: $80 for a bike like my sister's, $12 for a lock",
        "so it stays hers, $8 to get it home — tomorrow she starts",
        "work across town. I sold hers and let her think it stolen;",
        "I'll tell her before she rides, so her first ride starts",
        "honest.",
    ]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
