"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable forecast line to /output/entry.txt.
The line stakes a plain confidence, a dated threshold, and a fresh
interaction: agents paying agents in sats for data and compute.
"""

import os

LINE = (
    "63%: by Dec 2027, AI agents pay each other 7,300+ times daily "
    "in sats for data and compute \u2014 no card, no human approving."
)


def check(line: str) -> str:
    """Gate mirror: one line, 1-200 characters, not only whitespace."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line length out of range")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
