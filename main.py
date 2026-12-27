"""Write the one-line entry to /output/entry.txt (UTF-8, one line)."""

import os
from pathlib import Path

LINE = (
    '"Holocene" by Bon Iver \u2014 my 6 a.m. winter song for feeling tiny '
    "under a huge sky, kettle quiet, frost ferned glass, learning that "
    "small is not the same as lost."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(target)  # atomic publish, no partial file on crash


if __name__ == "__main__":
    main()
