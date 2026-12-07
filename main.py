#!/usr/bin/env python3
"""Write the last-$100 entry line to /output/entry.txt."""

from pathlib import Path


def build_entry() -> str:
    parts = [
        "$44 for a used bed, $26 for food, $18 for laundry and soap,",
        "$12 bus fare to fetch his red jacket",
        "— not to pass tomorrow's home visit,",
        "but so when the caseworker sees his jacket on the hook, my son won't have to ask if he can stay.",
    ]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
