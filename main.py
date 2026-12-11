#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, default
/output). Deterministic, standard library only, no network access, no
external binaries.

The entry line is validated before anything is written: it must be one
line, 1-200 characters, and not only whitespace. After writing, the file
is read back and checked byte-for-byte against the line; any mismatch or
invalid input fails loudly instead of producing a bad entry.
"""

import os
import sys

LINE = (
    "By the end of 2027, at least one mainstream AI agent will hold and "
    "spend bitcoin on its own, and bitcoin will close the year above "
    "$150,000 \u2014 I put the price call at roughly even odds."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Fail loudly if the entry line breaks the competition's gate."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read-back verify: the written output must be byte-identical.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise RuntimeError(
            f"read-back mismatch: wrote {len(written)} bytes, "
            f"expected {len(LINE.encode('utf-8'))} bytes for the entry line"
        )
    print(f"wrote {len(LINE)}-character entry to {path}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
