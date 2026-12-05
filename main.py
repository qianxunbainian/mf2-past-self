#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade - make.fun entry.

Writes exactly one line, addressed to my past self moments before a
painfully familiar memecoin trade, to /output/entry.txt.

Standard library only; no network access; deterministic output.
"""

import os

LINE = (
    "That coin's entire community is eleven guys and a buy bot, "
    "and all eleven are refreshing the chart waiting for a twelfth "
    "buyer \u2014 don't volunteer."
)


def output_path() -> str:
    """Where the entry is written: /output in the grading sandbox; when
    that is not writable (a local dry run as an unprivileged user), fall
    back to ./output so the entry can still be inspected."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
