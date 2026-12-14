#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original, funny one-liner about daily life with an
AI assistant to /output/entry.txt (1-140 characters, one line).
"""

import os

LINE = "I asked my AI for motivation. It scheduled a meeting with me, then cancelled it for lack of interest."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
