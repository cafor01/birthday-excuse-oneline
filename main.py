"""Write the deterministic birthday excuse as one validated UTF-8 line."""

import os
from pathlib import Path


MAX_CHARS = 200
LINE = (
    "I used your birthday to get a free dessert, then forgot to call you. "
    "In my defense, the staff made me feel very special."
)


def validate_line(line: str) -> None:
    """Reject empty, whitespace-only, multiline, or oversized entries."""
    if not line.strip():
        raise ValueError("Entry must contain non-whitespace text.")
    if any(separator in line for separator in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("Entry must be a single line without line separators.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Entry must be at most {MAX_CHARS} characters.")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
