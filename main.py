#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse to /output/entry.txt, falling back to
./entry.txt in the current directory when /output is not writable.
Standard library only.
"""

import os

# The entry: one line, delivered without explanation, as it should be.
EXCUSE = (
    "Sorry I'm late. My cat held my car keys for one (1) shrimp. "
    "Mine were frozen."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
FALLBACK_PATH = "entry.txt"


def write_excuse(text: str) -> str:
    """Write ``text`` plus a trailing newline; return the path used.

    Tries the competition output location first, creating the output
    directory if needed, and falls back to a local file on any
    operating-system error (for example, a read-only /output).
    """
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return OUTPUT_PATH
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return FALLBACK_PATH


def main() -> None:
    """Write the excuse to disk and echo it to standard output."""
    write_excuse(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
