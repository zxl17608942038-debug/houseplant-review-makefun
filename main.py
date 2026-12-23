#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review - one-liner for make.fun.

Corporate appraisal language applied to a plant: sparse August watering,
an apology to a yellow leaf, and a sticky note left for the holiday.
"""
import os
from pathlib import Path

LINE = "Meets expectations: watered me twice in August, apologized to my yellow leaf like it was a coworker, then went on holiday and left me with a sticky note."
LIMIT = 200


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
