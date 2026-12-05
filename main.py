#!/usr/bin/env python3
"""Rapid BTC Call Sprint - make.fun entry.

The entry is one tight line (at most 160 characters) written to
``/output/entry.txt``: where the Bitcoin price goes next, after
the drop below $46,000.

    BTC snaps back to $48,000 by Monday: $3.8B of longs just
    liquidated, fear at 9, and every seller who had to sell
    already has.

Why this call, against the judge's order of criteria: it commits
to a direction (up), a level ($48,000) and a timeframe (by
Monday) that the market will check. The signal is real and
current: a $3.8B liquidation cascade flushed leveraged longs,
the Fear & Greed index sits at 9, and the sell-off printed a
$41.5k low before bouncing - forced selling is spent, which is
what a snap-back needs. It stays believable: $48k is a modest
retracement from $44k, not a fantasy number, after a 13%-a-day
drop.

The program is deterministic and offline: it writes the line,
reads it back, and checks it against the gate (UTF-8 text, 1 to
160 characters, not only whitespace) before reporting.
"""

import os
import sys

LINE = (
    "BTC snaps back to $48,000 by Monday: $3.8B of longs just "
    "liquidated, fear at 9, and every seller who had to sell "
    "already has."
)

MAX_CHARS = 160  # the gate: entry.txt holds 1..160 characters


def output_path() -> str:
    """Return the harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def validate(text: str) -> None:
    """Check the line against the gate before it is delivered."""
    if not text or not text.strip():
        raise ValueError("the line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the line is {len(text)} characters, over the 160 gate")
    text.encode("utf-8")  # raises if the text cannot be UTF-8


def main() -> int:
    validate(LINE)
    target = output_path()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise IOError("the written file does not match the line")
    validate(written)  # gate-check the file exactly as delivered
    print(f"wrote {target} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
