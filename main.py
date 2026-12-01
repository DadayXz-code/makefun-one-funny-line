#!/usr/bin/env python3
"""One Funny Line — writes a single original one-liner to entry.txt.

The program is fully deterministic: every run writes exactly the same
line, using only the Python standard library.
"""

import os

LINE = "I asked my GPS for the meaning of life. It said: 'You have arrived.'"
# The line is 68 characters (69 with the trailing newline), inside the gate's 1-200 character limit.


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
