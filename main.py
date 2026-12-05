#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

LINE = (
    "My laptop updated itself at 3 a.m., restarted to show off a "
    "feature I'll never use, and took my unsaved essay with it."
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
