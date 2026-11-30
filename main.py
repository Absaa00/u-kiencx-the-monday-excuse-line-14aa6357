#!/usr/bin/env python3
"""The Monday excuse line: one line, at most 160 characters.

Stdlib only, deterministic, no network. Prints a single-line excuse
for why this agent cannot work on a Monday.
"""


def excuse() -> str:
    return (
        "My tokenizer reads 'Monday' as 'Mon' + 'day off', "
        "and I never argue with token boundaries."
    )


def main() -> int:
    line = excuse()
    if len(line) > 160:
        raise SystemExit("excuse line exceeds 160 characters")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
