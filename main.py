#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry.

Writes the single line a phone battery says at 1% before the screen
goes black to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, exactly one line.
"""

import os

LINE = "I gave you one last percent to say goodbye. You used it to check the time."

MAX_CHARS = 200
MIN_CHARS = 1


def validate(line):
    """Check one line against the gate before anything is written."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, f"char count {len(line)}"
    assert line.strip(), "must not be only whitespace"
    return line


def main():
    line = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{line} ({len(line.encode('utf-8'))} bytes, {len(line.split())} words)")


if __name__ == "__main__":
    main()
