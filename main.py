#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded as if by a cat, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (or ``/output/entry.txt`` when the
variable is unset). Pure Python standard library, no network, no model
calls, no randomness — fully deterministic.

The greeting (117 characters, one line, all ASCII):

    Hi, it's Beans. The red dot is back and I must go. Leave a message
    after the beep. If it's the vet, I was never here.

Why this line: it is a real voicemail greeting in the cat's own voice
("Hi, it's Beans ... Leave a message after the beep"), the joke is
built from two things only cats do — chasing the laser pointer's red
dot and dodging the vet — and the punch ("I was never here") lands
fast when read aloud. Kept to plain ASCII on purpose: 117 characters
is 117 bytes, and the competition's tie-break favours fewer bytes.
"""

import os
import sys

GREETING = (
    "Hi, it's Beans. The red dot is back and I must go. "
    "Leave a message after the beep. "
    "If it's the vet, I was never here."
)

MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the competition gate: one line, 1-120 chars, no control chars."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"greeting is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("greeting must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("greeting contains control characters")
    if not text.strip():
        raise ValueError("greeting must not be only whitespace")
    # The brief requires a REAL voicemail greeting, recorded as if by a cat:
    # it must invite the caller to leave a message, and carry a cat cue.
    lowered = text.lower()
    if "leave a message" not in lowered and "leave a meow" not in lowered:
        raise ValueError("greeting must invite the caller to leave a message")
    cat_cues = ("red dot", "vet", "purr", "meow", "tuna", "nap", "whisker", "litter", "cat")
    if not any(cue in lowered for cue in cat_cues):
        raise ValueError("greeting must carry a cat-specific cue")


def main() -> int:
    validate(GREETING)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(GREETING + "\n")
    print(f"wrote {len(GREETING)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
