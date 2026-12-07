#!/usr/bin/env python3
"""Write the last-$100 entry line to /output/entry.txt."""

from pathlib import Path


def build_entry() -> str:
    parts = [
        "$60 deposit for a room with a lock, $15 for clean sheets, soap and a towel,",
        "$10 bus fare, $15 for bread, milk and eggs",
        "— tonight, after two years of sleeping where anyone could walk in,",
        "I sleep behind a door only I can open, with the key in my pocket.",
    ]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
