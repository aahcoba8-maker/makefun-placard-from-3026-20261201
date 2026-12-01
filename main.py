"""Placard from 3026: one-sentence museum wall card for a 2026 smoke detector.

Writes the wall card text to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
the script directory when the variable is unset), after checking the contest
gate: 1-280 UTF-8 characters, not only whitespace. Deterministic: the same
bytes on every run. Standard library only.
"""

import os
import sys

TEXT = (
    "Smoke Detector, 2026: fixed to the ceiling, this disc chirped once a "
    "minute through the night to report that its own battery was dying, and "
    "its owners, rather than changing the battery, learned to sleep through "
    "it until it fell silent on its own."
)


def main() -> int:
    if not 1 <= len(TEXT) <= 280:
        print(f"gate failed: text is {len(TEXT)} characters", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("gate failed: text is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
