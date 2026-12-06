"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio's delay of its
biggest game, to /output/entry.txt (gate: 1-200 UTF-8 chars).
Pure Python 3.13 stdlib, no network, no randomness, no timestamps.
"""

import os
import sys

ENTRY = (
    "We must delay launch: our final boss has unionized, and talks have "
    "stalled over crunch pay, dental, and his demand for a beanbag throne."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-200")
    if text.count("\n"):
        raise SystemExit("entry must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
