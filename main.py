#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the apology a housecat gives after
knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it -- to entry.txt inside the output directory.

Python 3 standard library only. No network, no randomness: the
program is deterministic and produces byte-identical output on
every run.
"""

import os
import sys

ENTRY = (
    "Sorry I knocked your coffee onto the keyboard \u2014 "
    "I read your inbox over your shoulder this morning, "
    "and drowning it was the kindest edit I could make."
)

MAX_CHARS = 200


def output_path() -> str:
    """Return the entry file path, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(text: str) -> str:
    """Return the entry or raise ValueError if it fails the gate.

    Gate: UTF-8 text of 1 to 200 characters, not only whitespace,
    exactly one sentence (one terminal stop, at the very end, and
    no other sentence-ending punctuation anywhere inside).
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in text[:-1] for mark in ("!", "?", ".")):
        raise ValueError("entry must be exactly one sentence")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # raises if not encodable, before writing
    return text


def verify_written(path: str, text: str) -> None:
    """Re-read the written file and fail loudly if it differs."""
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("written file differs from the entry text")


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    try:
        verify_written(path, text)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
