"""Invent one tiny holiday for today and write it to /output/entry.txt.

The celebration honours a small, overlooked household treasure: the lint
quietly gathering in a coat pocket. It needs no shopping, no guests, and
no special equipment -- anyone can hold the festival this afternoon.
"""

import os
from pathlib import Path

# One line only: the holiday's name, then how to celebrate it today.
ENTRY = (
    "Pocket Lint Harvest Festival: empty one coat pocket, roll the lint "
    "into a tiny snowman, name it, and display it on the windowsill."
)

# The brief caps the whole entry at 140 characters; fail loudly if a
# future edit ever pushes the line past that limit.
assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters, over the 140 cap"


def main() -> None:
    """Write the holiday line, creating the output directory if needed."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
