"""Your Alarm Clock Writes Your Excuse Note.

Writes one funny line, in the alarm clock's own voice, to
/output/entry.txt for the make.fun program/v1 grader.
Standard library only.
"""

from pathlib import Path

# The excuse note. The clock owns the blame: it rang, got slapped
# silent again and again, and finally chose self-preservation.
LINE = (
    "Excuse his lateness: I rang at seven, he punched my snooze "
    "button nine times, and at some point self-defense became "
    "letting him sleep."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
