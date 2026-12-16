"""Write one original one-liner to /output/entry.txt.

Craft: a relatable meal prep setup, cause and effect in one breath,
and the twist saved for the final two words so it lands on first read.
"""

import os
from pathlib import Path

ENTRY = "I meal-prepped to save time, so now Thursday tastes exactly like reheated Sunday."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
