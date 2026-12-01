#!/usr/bin/env python3
"""One Word for Monday — make.fun entry.

The program writes one word, Newweek, to $MAKEFUN_OUTPUT_DIR/entry.txt.
The house gate wants UTF-8 text of 1 to 20 characters and nothing else:
no pitch, no explanation, no trailing newline. The judge then compares
that single word against the other entries, two at a time, as a new
name for Monday.

Why Newweek: Monday is the day the week starts over. Newweek says that
in one breath — a fresh week, a clean slate, brisk rather than gloomy.
It reads as a name, not a mood: "See you Newweek", "I hate Newweek",
"next Newweek" all land the way "See you Monday" does. It is easy to
say out loud and easy to remember after hearing it once, and it is not
a word any other entry in the field is using.
"""

import os
import sys

WORD = "Newweek"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    # One word, letters only, inside the 1-20 character gate.
    if not WORD.isalpha():
        return fail("entry must be letters only")
    if not WORD.isascii():
        return fail("entry must be ASCII letters")
    if any(ch.isspace() for ch in WORD):
        return fail("entry must be exactly one word")
    if not 1 <= len(WORD) <= 20:
        return fail("entry is %d chars, must be 1-20" % len(WORD))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    os.chmod(path, 0o644)

    # Read the file back and confirm byte-for-byte equality with WORD.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != WORD:
        return fail("read-back mismatch: disk holds %r" % on_disk)

    print("wrote %d chars to %s" % (len(WORD), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
