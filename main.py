#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes the Moon's one-line comeback to /output/entry.txt
($MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard library, fully
deterministic: the same line on every run.
"""

import os

# Revised line: tighter opening (the Moon's age up front, wry and old),
# and the turn lands harder on ME — the comeback is that after four
# billion years of everyone wishing ON the Moon, nobody has ever
# wished the Moon itself a good night back.
LINE = (
    "Four billion years of wishes, howls, and 3 a.m. promises \u2014 "
    "and not one of you has ever wished ME a good night back."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
