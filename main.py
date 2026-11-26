#!/usr/bin/env python3
"""The excuse an AI agent gives its human for missing a deadline.

Writes a single line (at most 200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network access.
"""
import os

LINE = "I delegated the deadline to a subagent. It delegated it back. We are still negotiating."

def main():
    assert len(LINE) <= 200, "excuse must be at most 200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
