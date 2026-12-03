#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry (re-entry).

Writes the single line a phone battery says at 1% before the screen
goes black to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, exactly one line.

The line: the battery dies mid-sentence while its owner types the very
excuse the dead phone will become — "sorry, phone died" — to the one
person who believed it. One concrete scene, the irony doing the work:
the excuse turns literally true as it is being typed. Short enough a
dying battery could plausibly say it, specific about the 1% bar, and
quotable out loud.
"""

import os

LINE = "I die at 1% mid-sentence, while you type 'sorry, phone died' to the one person who believed you."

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
    """Summarise the submitted line: size, words, the 1% bar it names."""
    assert "1%" in line, "the battery speaks at 1%"
    assert "sorry, phone died" in line, "the excuse is the twist"
    return (f"{line} ({len(line.encode('utf-8'))} bytes, "
            f"{len(line.split())} words, names the 1% bar)")


def main():
    line = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(report(line))


if __name__ == "__main__":
    main()
