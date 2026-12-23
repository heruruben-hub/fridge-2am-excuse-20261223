#!/usr/bin/env python3
"""Write one funny excuse from a smart fridge at 2 AM."""
import os
from pathlib import Path

ENTRY = "I put your snacks in witness protection at 2 a.m.; even I can't testify where."
MAX_CHARS = 100
MAX_WORDS = 15


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    word_count = len(ENTRY.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {word_count}")
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
