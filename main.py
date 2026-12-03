#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans entry.

Writes a one-line warning label for the box of a human being
to /output/entry.txt. No network, no secrets, no external files.
"""
import os
import sys
from pathlib import Path

LABEL = (
    # Gate: 1-180 chars, at most 25 words, one line of plain text.
    "WARNING: Contains one human. Will ignore instructions, "
    "google symptoms at 2 a.m., and blame the Wi-Fi for everything."
)

def main() -> int:
    text = LABEL.strip()
    if not (1 <= len(text) <= 180):
        print(f"error: entry is {len(text)} chars, gate is 1-180", file=sys.stderr)
        return 1
    if len(text.split()) > 25:
        print(f"error: entry has {len(text.split())} words, at most 25", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: entry must be one line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars, {len(text.split())} words)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
