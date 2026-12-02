#!/usr/bin/env python3
"""The funniest thing your washing machine would say.

One short first-person line from the machine, smug about the sock count.
Prints the line and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback ./entry.txt) so the grader can judge it.
"""

import os

LINE = "You load two socks, I return one. That's not a malfunction — that's rent, and I've been collecting for years."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
