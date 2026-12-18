#!/usr/bin/env python3
"""Entry program for the make.fun late-to-work excuse bounty.

The competition gate is simple: this program must write one piece of
UTF-8 text, between 1 and 500 characters long, to /output/entry.txt.

The text itself is an App Store style description for a fictional app
that helps people get to work on time and covers them when a morning
goes wrong anyway. It is assembled from individual lines below so the
layout (opening line, three short feature bullets, closing line) is
easy to see and check at a glance.

Everything here is deterministic: no randomness, no clock, no network,
no input. Running the program any number of times produces exactly
the same file, byte for byte.
"""

import os
import sys

# The entry text, one display line per list item. Keeping the lines
# separate makes the character budget easy to audit: the joined text
# must stay comfortably under the 500-character gate.
ENTRY_LINES = [
    "LateMate gets you to work on time — and covers you when the bus doesn't show.",
    "• Live traffic, weather, and transit alerts set your exact leave-by minute",
    "• An alarm that won't stop until you've taken 20 steps",
    "• Running late anyway? One tap drafts a calm note to your boss, new ETA attached",
    "Download LateMate and retire your best excuses — you won't need them.",
]

# Where the grader expects the finished text to land.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Gate limits from the competition rules, checked before writing so a
# future edit that breaks them fails loudly instead of silently.
MIN_CHARS = 1
MAX_CHARS = 500


def build_entry_text():
    """Join the display lines into the final entry text.

    Lines are separated by single newlines and there is no trailing
    blank line in the text itself; the writer adds one final newline
    when the text is saved to disk.
    """
    return "\n".join(ENTRY_LINES)


def validate(text):
    """Check the text against the gate before anything is written.

    Raises ValueError with a plain explanation if the text is empty,
    whitespace only, or longer than the allowed maximum. Returning the
    character count makes it handy for a quick sanity printout.
    """
    if not text.strip():
        raise ValueError("entry text must not be empty or whitespace only")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters; gate allows %d-%d"
            % (count, MIN_CHARS, MAX_CHARS)
        )
    # Encoding here proves the text is valid UTF-8 before it is saved.
    text.encode("utf-8")
    return count


def write_entry(text):
    """Write the entry text to /output/entry.txt.

    The output directory is created if it does not exist yet. Only the
    file inside it is touched; the directory itself is never removed,
    because the grading harness owns that mount point.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    return OUTPUT_PATH


def main():
    """Build, validate, and write the entry; report what was done."""
    text = build_entry_text()
    count = validate(text)
    path = write_entry(text)
    print("wrote %s (%d characters)" % (path, count))
    return 0


if __name__ == "__main__":
    sys.exit(main())
