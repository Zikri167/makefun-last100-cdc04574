"""Last-hundred entry writer.

Builds a single spending line from small text fragments and
stores it where the harness expects to find it.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

_FRAGMENTS = (
    "$44 for a used bed, ",
    "$26 for food, ",
    "$18 for laundry and soap, ",
    "$12 bus fare to fetch his red jacket — ",
    "not to pass tomorrow's home visit, ",
    "but so when the caseworker sees his jacket on the hook, ",
    "my son won't have to ask if he can stay.",
)


def _assemble() -> str:
    return "".join(_FRAGMENTS)


def _store(line: str) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    _store(_assemble())


if __name__ == "__main__":
    main()
