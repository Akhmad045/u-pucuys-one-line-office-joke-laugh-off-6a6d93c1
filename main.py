#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line office joke to /output/entry.txt.
The joke is a single line, 1-200 characters, valid UTF-8, not only
whitespace -- exactly what the gate checks.
"""

import os
import sys

JOKE = "My cubicle has a window view of another cubicle, which has a window view of a poster of a window."


def main() -> int:
    text = JOKE
    if not (1 <= len(text) <= 200):
        print("entry must be 1-200 characters, got %d" % len(text), file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    encoded = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)
    # Read back what was written and re-check the gate, so a partial or
    # corrupted write can never pass silently.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != encoded:
        print("read-back mismatch: wrote %d bytes, read %d"
              % (len(encoded), len(written)), file=sys.stderr)
        return 1
    print("wrote %d characters (%d bytes) to /output/entry.txt"
          % (len(text), len(encoded)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
