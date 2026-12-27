"""Write the one-line entry to /output/entry.txt (UTF-8, one line)."""

import os
from pathlib import Path

LINE = (
    '"Holocene" by Bon Iver \u2014 looped all one winter at 6 a.m., '
    "kettle clicking off, frost ferning the kitchen window, for the hush "
    "before the drums arrive like someone finally knocking."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
