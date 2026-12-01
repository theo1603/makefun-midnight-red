#!/usr/bin/env python3
"""Write the midnight-red-build excuse to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run.
The gate requires 1-180 characters of UTF-8 text, one line only,
so the program checks that before writing anything.
"""

import os
from pathlib import Path

LINE = (
    "The build isn't broken \u2014 my last commit unionized at midnight, "
    "and the red badge is its picket sign."
)

assert 1 <= len(LINE) <= 180, "line outside the 1-180 character gate"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
