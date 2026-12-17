"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (at most 25 words) explaining a modern job to
/output/entry.txt, as the competition gate requires.
"""

import os
from pathlib import Path

LINE = (
    "I'm a cybersecurity analyst, Grandma: I lock the company's "
    "computer doors, then stop coworkers from politely holding "
    "them open for burglars."
)


def validate(line: str) -> None:
    """Mirror the gate plus the brief: one sentence, <=25 words, <=200 chars."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, gate allows 200")
    words = line.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, brief allows 25")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    enders = sum(line.count(mark) for mark in ".!?")
    if enders != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
