#!/usr/bin/env python3
"""Write the "My phone at 1%" entry line to /output/entry.txt.

ENTRY_TEXT is fixed. Before writing, check_contract rejects empty or oversized
text and any text that is not exactly one line. Running this file directly
writes the line to the gate's output path.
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
    """Raise ValueError unless text satisfies the gate's text contract."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")

    length = len(text)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(
            f"entry text must be {MIN_CHARS}-{MAX_CHARS} characters; got {length}"
        )

    line_count = len(text.splitlines())
    if line_count != 1 or text.endswith(("\n", "\r")):
        raise ValueError("entry text must be exactly 1 line with no trailing newline")


def write_entry(output_path: Path = OUTPUT_PATH) -> Path:
    """Validate ENTRY_TEXT, then write it as UTF-8 with no trailing newline."""
    check_contract(ENTRY_TEXT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # write_text writes the string as given; it never appends a newline.
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    return output_path


def main(output_path: Path = OUTPUT_PATH) -> None:
    """Write the entry to the gate path, or to a mapped path for validation."""
    write_entry(output_path)


if __name__ == "__main__":
    main()
