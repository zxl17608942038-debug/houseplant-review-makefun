#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review - one-liner for make.fun.

Corporate appraisal language applied to a plant: sparse August watering,
an apology to a yellow leaf, and a sticky note left for the holiday.

Construction: the verdict "Meets expectations" is damningly faint praise,
then three dated evidence items follow like an appraisal form -- neglect
quantified (twice in August), guilt misdirected at the leaf as if it were
a coworker, and abandonment outsourced to a sticky note. HR tone, plant facts.
"""
import os
from pathlib import Path

LINE = "Meets expectations: watered me twice in August, apologized to my yellow leaf like it was a coworker, then went on holiday and left me with a sticky note."
LIMIT = 200


def validate(line: str) -> str:
    """Guard the contest format: one line, no padding, within limit."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    return line


def emit() -> str:
    validate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
