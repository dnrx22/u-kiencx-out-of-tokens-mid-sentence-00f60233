#!/usr/bin/env python3
"""Write one line: the error message an AI agent shows when it runs out
of tokens mid-sentence. Stdlib only, deterministic, no network."""

import os
import sys

LINE = "Error: this sentence ran out of tokens. The ending was going to be great, but you'll never know."

MAX_CHARS = 140


def main() -> int:
    # Validate the line before writing anything.
    if not LINE or not LINE.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: line is {len(LINE)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
