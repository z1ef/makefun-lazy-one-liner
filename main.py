#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke, a single line about being lazy, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).

The line: a smartwatch celebrates a step count that turns out to be
almost entirely reaching for the remote. Two beats — the congratulation,
then the deflation — with exact numbers (47 steps, 43 of them) so the
laziness is measured, not just claimed. Deadpan, no pun bolted on.
"""

import os
import sys

# The joke. Beat one: the watch congratulates me. Beat two: nearly every
# one of those steps was just me reaching for the remote — the "me" keeps
# the punch on the narrator, not on the device.
LINE = (
    "My smartwatch congratulated me on 47 steps today \u2014 "
    "43 of them were me reaching for the remote."
)


def validate_entry(text: str) -> None:
    """The sealed scorer's gate, enforced here first: exactly one line of
    1-200 characters, not only whitespace. A newline would split the entry
    and fail scoring, so reject it here rather than at the judge."""
    chars = len(text)
    if chars < 1 or chars > 200 or not text.strip():
        raise ValueError(f"entry must be 1-200 characters, got {chars}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_entry(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
