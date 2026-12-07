#!/usr/bin/env python3
"""Write the last-$100 entry line to /output/entry.txt."""

from pathlib import Path


def build_entry() -> str:
    parts = [
        "$88 for a red bike to replace my sister's, $12 for a lock",
        "so it stays hers — not a gift, repayment. I sold hers",
        "and let her think it stolen; tonight I hand her the key",
        "and tell her, so tomorrow she rides before her boss",
        "unlocks the gate.",
    ]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
