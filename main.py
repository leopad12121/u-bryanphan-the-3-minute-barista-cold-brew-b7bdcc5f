"""Cold brew concentrate formula, written to entry.txt.

The entry is a single fixed text (179 chars, inside the 180 cap):
grams, grind cue, steep time, dilution and the anti-bitterness
secret, in the order a home barista would follow them.
"""

import os
from pathlib import Path

ENTRY = (
    "100g coffee, coarse like breadcrumbs, + 800g cold water. "
    "Stir, cover, steep 16h on the counter. Strain, chill, dilute 1:1. "
    "Secret: never squeeze the filter—bitterness stays in it."
)


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    landed = destination.read_text(encoding="utf-8")
    if landed != ENTRY:
        raise SystemExit("entry.txt round-trip mismatch")
    print(f"cold brew entry verified ({len(ENTRY)} chars) -> {destination}")
    return destination


if __name__ == "__main__":
    emit()
