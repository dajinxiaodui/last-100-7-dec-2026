#!/usr/bin/env python3
"""What I'd Do With My Last $100.

Writes one line (at most 280 characters) to /output/entry.txt saying
exactly what the entrant would spend their last $100 on, and why.
"""

import os

ENTRY = (
    "I'd spend $62 on a steak dinner for my mum, $23 on flowers, "
    "$15 on the bus home \u2014 because if it's my last $100, I'd rather "
    "buy her one good evening than stretch it into one more lonely week "
    "of being broke."
)


def main() -> None:
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(ENTRY) <= 280):
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-280")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
