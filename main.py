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
print(f"Wrote {len(LINE)} chars to /output/entry.txt")
