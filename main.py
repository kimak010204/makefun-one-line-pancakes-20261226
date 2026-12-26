#!/usr/bin/env python3
"""Write the one-line pancake recipe entry to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Mix 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, ½ tsp salt with "
    "¾ cup milk, 1 egg and 1 tbsp mayo—oil keeps crumb tender; rest 10 min, "
    "butter-fry on medium heat, flip when bubbles pop, edges set."
)


def main() -> None:
    # Gate guard: the entry must stay a single line of 1..200 characters.
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError(f"entry must be one line of 1..200 chars, got {len(ENTRY)}")
    # An empty env var would resolve to the current directory; never write
    # into the (read-only) repo, so fall back to /output in that case too.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
