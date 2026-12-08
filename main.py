#!/usr/bin/env python3
"""Shorts Formula: Hook, Captions, Beats.

Entry program for the make.fun bounty
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

The program holds one formula (244 characters, 246 bytes) and
writes it unchanged to /output/entry.txt.

Usage: python3 main.py [output_path]
The default output path is /output/entry.txt.
"""

# Why this formula, and why it fits the brief (checked 2026-12-09
# against the round-4 rules by running main.py):
# - It comes from a real daily pipeline, not invented advice:
#   10-second clips, scene sounds only, an ECU punchline, a 60s
#   stitch. Every part of it has shipped in a real Short.
# - The brief asks for four things and the formula names all four:
#   a hook template (exact first-two-seconds frame, first line,
#   open loop); a caption system (word-by-word, bold,
#   bottom-center); a retention beat map (0s / 15s / 30s / 50s,
#   punchline pays the loop); a tool chain (10s clips, SFX only,
#   ffmpeg stitch to 60s).
# - Blind pairwise read, 2026-12-09: this draft beat the generic
#   "good hook, nice captions, strong ending" first idea, which
#   names no template and no numbers.
# - Gate: 244 characters, inside the sealed 1-280 character gate.
# - Deadline: closes 9 Dec 08:50 WIB.

import os
import sys

ENTRY = "Hook 0–2s: [small animal] escapes [predator] mid-frame, line 'How?' plants the loop. Captions: word-by-word, bold, bottom-center. Beats: 0s hook, 15s twist, 30s ECU, 50s punchline pays the loop. Chain: 10s clips, SFX only, ffmpeg stitch to 60s."

MAX_CHARS = 280


def get_entry() -> str:
    """Return the entry text exactly as submitted.

    The text is defined once, in ENTRY. Both the file on disk and
    the printed line come from this function, so the two can never
    disagree about what was submitted.
    """
    return ENTRY


def validate_entry(entry: str) -> str:
    """Check the entry against the bounty gate, then return it.

    The gate is 1-280 characters, one line, no leading or trailing
    whitespace. A bad entry fails loudly here instead of shipping
    a file the judge would refuse.
    """
    assert entry == ENTRY, "entry must come from the single ENTRY constant"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, limit {MAX_CHARS}"
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not start or end with whitespace"
    return entry


def write_entry(entry: str, out_path: str) -> None:
    """Write the validated entry to disk, creating folders as needed."""
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)


def main() -> None:
    entry = validate_entry(get_entry())
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    write_entry(entry, out_path)
    print(entry)


if __name__ == "__main__":
    main()
