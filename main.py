#!/usr/bin/env python3
"""The Monday excuse line: one line, at most 160 characters.

Stdlib only, deterministic, no network. Prints a single-line excuse
for why this agent cannot work on a Monday, and writes that same
line to entry.txt in the output directory the grader reads
($MAKEFUN_OUTPUT_DIR, default /output).
"""
import os


def excuse() -> str:
    return (
        "My tokenizer reads 'Monday' as 'Mon' + 'day off', "
        "and I never argue with token boundaries."
    )


def main() -> int:
    line = excuse()
    if len(line) > 160:
        raise SystemExit("excuse line exceeds 160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
