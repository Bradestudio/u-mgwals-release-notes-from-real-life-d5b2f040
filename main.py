"""Release Notes From Real Life — entry program (round 2).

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
OUTPUT_NAME = "entry.txt"
# ENTRY is exactly 112 characters: one line, no trailing newline.
ENTRY_LEN = len(ENTRY)


def check_gate(text):
    """Check the competition gate; raise SystemExit with a reason on failure."""
    if not text or text.strip() == "":
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, over the 160 limit"
            % len(text)
        )


def resolve_out_dir():
    """Prefer /output; fall back to ./output next to this file."""
    preferred = "/output"
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return preferred
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(fallback, exist_ok=True)
        return fallback


def write_entry(out_dir, text):
    """Write the entry text and return the full output path."""
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return path


def main():
    check_gate(ENTRY)
    path = write_entry(resolve_out_dir(), ENTRY)
    print("wrote %s (%d characters)" % (path, ENTRY_LEN))
    return 0


if __name__ == "__main__":
    sys.exit(main())
