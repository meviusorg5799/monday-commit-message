#!/usr/bin/env python3
"""Copy the bundled entry.txt to the make.fun output directory.

Reads entry.txt beside this script, validates that it is a single
non-empty line of 1-200 characters, and writes it plus a trailing
newline to /output/entry.txt or $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same input always produces the same output.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"

    if not source.is_file():
        print(
            f"error: required source file entry.txt not found beside main.py "
            f"(expected at {source}); check that the bundle includes entry.txt",
            file=sys.stderr,
        )
        return 1

    try:
        text = source.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: could not read {source}: {exc}", file=sys.stderr)
        return 1
    except UnicodeDecodeError as exc:
        print(f"error: {source} is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # Strip only trailing newlines; the entry itself must be one line.
    line = text.rstrip("\r\n")
    if not line.strip():
        print(
            "error: entry.txt must contain one non-empty line (found empty/whitespace only)",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print(
            "error: entry.txt must be exactly one line (found embedded newline)",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(line) <= 200:
        print(
            f"error: entry.txt must be 1-200 characters (got {len(line)})",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "entry.txt"
        output_path.write_text(line + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"error: could not write output entry.txt in {output_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
