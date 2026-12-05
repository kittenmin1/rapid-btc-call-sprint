#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

The call: Bitcoin snaps back to $48,000 by Monday.

Bitcoin is sitting near $44,000 after a one-day slide that took it
under $46,000 to an intraday low near $41,500. About $3.8B of long
positions were liquidated in the flush, and the Fear & Greed index
reads 9 — extreme fear. When the forced selling is exhausted, the
sellers who had to sell have already sold, so the snap-back is the
trade: a fast rebound to $48,000 by Monday.

This program exists only to deliver that one line to the harness.
It checks the line against the competition gate (non-empty, not
only whitespace, valid UTF-8, at most 160 characters), writes it
to ``/output/entry.txt`` with no trailing newline, reads the file
back, and confirms the bytes on disk match the line exactly.
Python standard library only; deterministic and offline.
"""

import os
import sys

CALL = (
    "BTC snaps back to $48,000 by Monday: $3.8B of longs just "
    "liquidated, fear at 9, and every seller who had to sell "
    "already has."
)
LIMIT = 160  # competition gate: at most 160 characters


def check(text):
    """Raise unless the line passes the gate."""
    if not text:
        raise ValueError("entry line is empty")
    if not text.strip():
        raise ValueError("entry line is only whitespace")
    text.encode("utf-8")  # raises if the line is not valid UTF-8
    if len(text) > LIMIT:
        raise ValueError(
            "entry line is %d characters, over the %d-character gate"
            % (len(text), LIMIT)
        )


def choose_out():
    """Harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".probe")
        with open(probe, "w") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join("/output", "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def run():
    check(CALL)
    target = choose_out()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(CALL)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != CALL:
        raise IOError("read-back mismatch in %s" % target)
    # The judge reads bytes, not the string in memory: re-check what
    # is actually on disk — no trailing newline byte, and the decoded
    # bytes must still pass the gate, or a write slip fails here.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise IOError("trailing newline byte in %s" % target)
    check(raw.decode("utf-8"))
    print("wrote %s (%d characters, no trailing newline)"
          % (target, len(back)))
    return 0


if __name__ == "__main__":
    sys.exit(run())
