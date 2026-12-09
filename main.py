"""Best Excuse Wins — one killer excuse line.

Writes a single-sentence excuse for missing a deadline to entry.txt.
The line is the entry itself; nothing is random and nothing is read
from elsewhere, so every run produces byte-identical output. The file
is written with no trailing newline, exactly as the gate requires.
"""

import os
import sys

LINE = "The deadline moved and I didn't — technically, that's on the deadline."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
