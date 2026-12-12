#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent.

The program is deterministic: it always writes the same single line,
followed by one trailing newline, to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), and prints that line to stdout.
"""

import os

ENTRY_TEXT = (
    "Keep a pocket notebook for every surprise on day one: "
    "tomorrow's wisdom is just today's confusion, written down before you learned to hide it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
