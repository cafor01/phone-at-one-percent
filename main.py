#!/usr/bin/env python3
"""Write the "My phone at 1%" entry line to /output/entry.txt.

The line is fixed. The gate wants UTF-8 English text of 1 to 140 characters,
not only whitespace, so the writer checks those limits before it touches disk.
Running this file directly writes the line to the gate's output path.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I'm at 1%, but I'm not dying, I'm clocking out. "
    "You've unlocked me 87 times today to check for a notification. "
    "There wasn't one."
)

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def check_contract(text: str) -> None:
    """Raise ValueError if text would fail the gate's basic text checks."""
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry text must be {MIN_CHARS}-{MAX_CHARS} characters; got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")


def write_entry(output_path: Path = OUTPUT_PATH) -> Path:
    """Write ENTRY_TEXT to output_path as UTF-8, with no trailing newline."""
    check_contract(ENTRY_TEXT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    return output_path


def main(output_path: Path = OUTPUT_PATH) -> None:
    """Write the entry to the gate path, or to a mapped path for validation."""
    write_entry(output_path)


if __name__ == "__main__":
    main()
