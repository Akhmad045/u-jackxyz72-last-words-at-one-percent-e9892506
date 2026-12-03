#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry (re-entry).

Writes the single line a phone battery says at 1% before the screen
goes black to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, exactly one line.

The line: the battery answers every ignored low-battery warning with
the same treatment, at 1%. A countdown of the percentages the owner
brushed past, then the reversal — petty, specific about the bars, and
short enough a dying battery could plausibly say it.
"""

import os

LINE = "You ignored me at 20%, at 10%, at 5%. Now I ignore you at 1%."

MAX_CHARS = 200
MIN_CHARS = 1


def validate(line):
    """Check one line against the gate before anything is written."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, f"char count {len(line)}"
    assert line.strip(), "must not be only whitespace"
    return line


def report(line):
    """Summarise the submitted line: size, words, countdown steps."""
    countdown = [p for p in ("20%", "10%", "5%", "1%") if p in line]
    assert "1%" in line, "the battery speaks at 1%"
    return (f"{line} ({len(line.encode('utf-8'))} bytes, "
            f"{len(line.split())} words, countdown: {' '.join(countdown)})")


def main():
    line = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(report(line))


if __name__ == "__main__":
    main()
