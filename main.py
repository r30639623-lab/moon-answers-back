#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

A tiny program: it writes the Moon's one-line comeback to
``entry.txt`` inside the grader's output directory. Standard library
only, no network, fully deterministic — every run writes the same
bytes, so the two grading runs always agree.
"""

import os
import sys
from pathlib import Path

LINE = (
    "You spent years howling wishes at me. I heard all of them. "
    "I just didn't answer because, honestly, most of them were about your ex."
)


def main() -> int:
    if not 1 <= len(LINE) <= 240 or not LINE.strip():
        print("entry line fails the 1-240 character gate", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
