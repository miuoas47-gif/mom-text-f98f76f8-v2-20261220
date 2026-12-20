#!/usr/bin/env python3
"""Write one text message from a mom who has just learned to text.

The joke: Mom treats the phone's "Delivered" receipt like a parcel
tracking notice, so she waits at the front door for a package that
was only ever a text message -- then worries about tipping for it.
"""

import os
from pathlib import Path

LINE = (
    "Sweetie, it's Mom. Your text said 'Delivered,' so I waited "
    "by the front door for 3 hours. Do I tip the mailman?"
)

MAX_CHARS = 120


def validate(line: str) -> str:
    """Enforce the one-liner contract before anything is written."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("ascii")  # keep the output byte-stable everywhere
    return line


def main() -> int:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
