"""The Houseplant Intervention — one-line excuse for being late to work.

Why this line won the local duel: it avoids the tired traffic/alarm/dog
cliches, sets up a surprising but harmless scene (a houseplant staging an
intervention about screen time — a relatable modern guilt), and pays it off
with a politeness trap: leaving mid-speech would be rude. Ridiculous, yet
the kind of thing you could actually say to a boss with a straight face.
At 109 characters it sits comfortably inside the 1-140 gate and reads
aloud in one breath.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my houseplant staged an intervention about my "
    "screen time, and leaving mid-speech felt rude."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line unchanged if it passes the single-line length gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    return line


def main() -> None:
    line = validate(LINE)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
