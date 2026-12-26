#!/usr/bin/env python3
"""One-line ramen recipe entry.

The whole entry is a single sentence: broth, tare, noodle timing,
toppings, and the one trick (a scalded bowl) in under 200 characters.
"""

from pathlib import Path

LINE = (
    "Boil pork bones and ginger 8 hours, skim, season with soy-mirin tare "
    "and black garlic oil, add fresh noodles cooked 90 seconds, top with "
    "chashu, ajitama and scallions, and scald the bowl first."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        return grader_dir / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    output_path().write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
