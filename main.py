#!/usr/bin/env python3
"""Write the last-$100 entry line to /output/entry.txt."""

from pathlib import Path


def build_entry() -> str:
    parts = [
        "Last $100: $70 to fix my friend's broken guitar neck, $15 for",
        "strings, $15 for a cab to take it to him tonight — tomorrow",
        "he plays his daughter's wedding. I broke his guitar's neck",
        "long ago and hid the guitar in my closet; I'll tell him after",
        "he plays, so his hands stay steady.",
    ]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
