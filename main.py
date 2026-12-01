"""Release Notes From Real Life — entry program.

Writes a single one-line, brutally honest changelog entry about an
everyday habit to /output/entry.txt (or ./output/entry.txt when /output
is unavailable, e.g. during local testing).

Stdlib only, deterministic, no network, no clock, no file reads outside
this repository. The entry text is a fixed constant; the program asserts
the competition gate (1-160 characters, one line, not only whitespace)
before writing anything.
"""

import os
import sys

ENTRY = (
    "v1.9.3 \u2014 Fixed: fridge opened 11 times today and still empty. "
    "Hope now listed as a feature; shipped as intended."
)

MAX_CHARS = 160


def gate(text):
    """Assert the competition gate; raise SystemExit on failure."""
    if not text or text.strip() == "":
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, over the 160 limit"
            % len(text)
        )


def main():
    gate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
