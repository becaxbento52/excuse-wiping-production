#!/usr/bin/env python3
"""make.fun entry: The Excuse You Blurt Out After Wiping Production.

Writes one line (117 characters, within the 1-140 limit) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only; deterministic:
the same bytes are written on every run.
"""

import os

LINE = "It wasn't a delete, it was a migration — production just migrated to a better place, and the backup migrated with it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
