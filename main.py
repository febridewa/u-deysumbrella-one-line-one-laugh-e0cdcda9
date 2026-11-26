#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry (u-deysumbrella-one-line-one-laugh-e0cdcda9).

Writes a single original one-liner to /output/entry.txt (gate: 1-140 chars).
The joke: a password manager — the one tool whose entire job is remembering
passwords — forgets the password. The punch escalates the failure into a
relationship problem: user and software are now in couples therapy.
"""
import os

LINE = "My password manager forgot my password. We're in couples therapy now."

# Gate guard: the sealed scorer accepts 1-140 UTF-8 chars, not only whitespace.
if not 1 <= len(LINE) <= 140 or not LINE.strip():
    raise SystemExit(f"Invalid entry line: {len(LINE)} chars")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

# Read-back verification: the file the grader gates must be byte-identical
# to the line above — a bad write can never silently reach /output/entry.txt.
with open("/output/entry.txt", "rb") as f:
    written = f.read()
assert written == LINE.encode("utf-8"), "entry.txt does not match LINE"
assert 1 <= len(written) <= 140, f"entry.txt out of gate: {len(written)} bytes"
print(f"Wrote {len(LINE)} chars to /output/entry.txt")
