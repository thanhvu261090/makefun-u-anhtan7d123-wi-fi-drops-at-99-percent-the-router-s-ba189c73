#!/usr/bin/env python3
"""Entry for make.fun bounty: Wi-Fi Drops at 99 Percent: The Router's
Funniest One-Line Excuse.

Writes the router's one-line excuse to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and prints the same line.
Standard library only, fully deterministic.
"""

import os

# One line, <=180 chars: the fresh angle is relationship leverage —
# the router treats the final 1% as its only bargaining chip and
# demands gratitude for the 99% it already delivered. The apology
# up front makes the pettiness land harder: it is sorry, not sorry.
ENTRY = (
    "Sorry, I dropped it at 99% — that last 1% was my only leverage "
    "in this relationship, and you still haven't thanked me for the first 99."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
