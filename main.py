#!/usr/bin/env python3
"""BTC Tomorrow entry: write the one-sentence BTC call to entry.txt.

Stdlib only. No network, no file reads. Deterministic: the call is a
constant, so every run writes byte-identical output.
"""

import os
import sys

CALL = (
    "Bitcoin slides to $44,900 tomorrow as traders de-risk into the "
    "December 9 FOMC decision, the bounce off Saturday's $41,334 low "
    "already rejected at $48,563; a daily close above $48,600 kills the call."
)

MAX_CHARS = 400


def main():
    if not CALL.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if len(CALL) > MAX_CHARS:
        print(f"entry is {len(CALL)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in CALL or "\r" in CALL:
        print("entry must not contain a line break", file=sys.stderr)
        return 1
    if not all(ord(c) < 128 for c in CALL):
        print("entry must be ASCII", file=sys.stderr)
        return 1
    data = CALL.encode("utf-8")
    if len(data) > MAX_CHARS:
        print(f"entry is {len(data)} bytes, over {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
