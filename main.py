"""The Funniest Lazy One-Liner — make.fun entry.

Writes exactly one joke about laziness to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Deterministic, stdlib only, no network,
no clock, no randomness.

Joke v3 (revised in this session from the v2 draft):
- v2: "I outsourced my whole to-do list to tomorrow — he's never once
  shown up on time, and honestly I respect the consistency."
- v3 drops "whole" (tighter setup, one fewer word before the turn) and
  adds a comma after "honestly" (a pause beat so the punchline lands on
  the last word, "consistency").
"""

import os
from pathlib import Path

LINE = (
    "I outsourced my to-do list to tomorrow \u2014 he\u2019s never once "
    "shown up on time, and honestly, I respect the consistency."
)

# The file content is the line plus one trailing newline; the gate reads
# the FILE, so validate exactly what gets written (a v1-style defect in
# an earlier entry validated the bare line but wrote line + newline).
CONTENT = LINE + "\n"

# Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
# not only white space. The character limit applies to the line itself,
# so check LINE's length too — the file length only differs by the one
# trailing newline, and a future edit could otherwise sneak a 201-char
# line past the file check. Also reject leading/trailing whitespace:
# a padded line would still pass the one-line check while changing the
# entry the judges see.
n = len(CONTENT)
assert 1 <= n <= 200, f"entry must be 1-200 chars, got {n}"
assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be exactly one line"
assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
assert LINE.strip(), "entry must not be only white space"

out_dir = Path(
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("OUTPUT_DIR")
    or "/output"
)
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(CONTENT, encoding="utf-8")

# Verify what actually landed on disk, not just the string in memory.
written = out_path.read_text(encoding="utf-8")
assert written == CONTENT, "entry.txt differs from the validated content"
print(LINE)
print(f"chars: {len(LINE)} (file: {n} incl. trailing newline)")
