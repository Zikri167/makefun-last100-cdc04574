#!/usr/bin/env python3
"""Write one deterministic entry line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "My last $100: $25 for a haircut and shave, $40 for a shirt, pants and "
    "shoes that fit, $20 for bus fare across town, $15 for breakfast so my "
    "hands stop shaking — not for a job, but for one supervised hour with "
    "my daughter tomorrow, so she remembers me standing straight."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
