"""Your Alarm Clock Writes Your Excuse Note.

Writes one funny line, in the alarm clock's own voice, to
/output/entry.txt for the make.fun program/v1 grader.
Standard library only.
"""

from pathlib import Path

# The excuse note. The clock owns the blame: it rang on time, got
# slapped silent nine times, and finally chose self-preservation
# over a tenth slap. The specific count sells the surrender.
LINE = (
    "Please excuse him: I rang at seven sharp, he slapped my snooze "
    "button nine times, and by the ninth slap self-defense meant "
    "letting him sleep."
)

OUTPUT_PATH = Path("/output/entry.txt")

# The grader gate: UTF-8 text of 1 to 200 characters, one line.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the entry gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("excuse note must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse note is {len(line)} chars, gate is 1-200")
    if not line.strip():
        raise ValueError("excuse note must not be only white space")
    return line


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
