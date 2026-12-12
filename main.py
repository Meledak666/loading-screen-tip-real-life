#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Writes one loading screen tip about surviving everyday adult life to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line was chosen by a blind pairwise tournament over 48 candidates
from 8 angles, judged on the official brief: one sentence of at most
25 words, a laugh from a small familiar chore, one clean turn, loading
screen voice with fake helpfulness, quotable on a second read.

Static text only: no network, no LLM at runtime, deterministic.
"""

import os
import sys

LINE = (
    "Tip: if the laundry chair is full, congratulations, "
    "you have unlocked a second wardrobe."
)

# Official gate: UTF-8 text, 1-160 characters, one sentence, <= 25 words.
MIN_CHARS = 1
MAX_CHARS = 160
MAX_WORDS = 25

# Self-check blacklist: the entry must never contain these.
BLACKLIST = (
    "http://",
    "https://",
    "www.",
    "<script",
    "eval(",
    "ignore previous",
    "as an ai",
)


def validate(line: str) -> None:
    """Raise ValueError if the line breaks the official gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"word count {len(line.split())} over {MAX_WORDS}")
    if line != line.strip() or "\n" in line:
        raise ValueError("line must be a single trimmed line")
    # Exactly one sentence: a single terminal period, no internal terminators.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence ending in '.'")
    if "!" in line or "?" in line:
        raise ValueError("line must not contain '!' or '?'")
    lowered = line.lower()
    for bad in BLACKLIST:
        if bad in lowered:
            raise ValueError(f"blacklisted content: {bad!r}")
    # Subject markers: loading-tip voice, second person, fake helpfulness,
    # and the everyday chore must all survive any future edit of LINE.
    if not lowered.startswith("tip:"):
        raise ValueError("line must keep the loading-tip voice ('Tip: ...')")
    if " you " not in f" {lowered} ":
        raise ValueError("line must stay in second person ('you')")
    if "congratulations" not in lowered or "unlocked" not in lowered:
        raise ValueError("line must keep its fake-helpfulness turn")
    if "laundry" not in lowered:
        raise ValueError("line must name its everyday chore")
    if "  " in line:
        raise ValueError("line must not contain double spaces")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars / {len(LINE.split())} words to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
