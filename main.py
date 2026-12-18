"""The 3-Minute Barista Cold Brew Concentrate Formula — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = '100g coffee, coarse like breadcrumbs, + 800g cold water. Stir, cover, steep 16h on the counter. Strain, chill, dilute 1:1. Secret: never squeeze the filter—bitterness stays in it.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
