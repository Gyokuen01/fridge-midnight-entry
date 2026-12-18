#!/usr/bin/env python3
"""Write the one-line fridge-at-midnight entry to entry.txt."""

import os
import sys
from pathlib import Path

ENTRY = (
    "At midnight I open the fridge for a snack and find only ingredients, "
    "which is just food asking me to do homework before I can eat it."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path(__file__).resolve().parent / "output"


def main() -> int:
    text = ENTRY
    # A one-liner must stay on a single line: reject embedded line breaks
    # so the written file always holds exactly one sentence.
    if "\n" in text or "\r" in text:
        print("entry must be a single line without line breaks", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
