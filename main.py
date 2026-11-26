#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one fortune-cookie message for a software engineer to
/output/entry.txt. Stdlib only, no network, no randomness, no clock:
every run produces the exact same bytes.
"""

import os
import sys
from pathlib import Path

# The fortune: one line, 68 characters, original.
# Fortune-cookie prediction form ("You will..."); the joke is a true,
# instantly recognizable dev pain — a throwaway 'temp' variable that
# becomes permanent — and the funniest word, "employment", sits last.
FORTUNE = "You will name a variable 'temp' and it will outlive your employment."

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> int:
    # The gate counts the file's characters (1-120, not only whitespace),
    # so write exactly the line with no trailing newline.
    text = FORTUNE.strip()
    assert 1 <= len(text) <= 120, f"fortune is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "fortune must be a single line"
    assert text.strip(), "fortune must not be only whitespace"

    # Create the output folder if needed, but never remove it; only its
    # contents are ours to manage (here: just the one file we write).
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text, encoding="utf-8")

    print(f"wrote {OUTPUT_FILE} ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
