"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: standard library only, no clock, no randomness, no network,
no file reads. The output file holds exactly the entry line, with no
trailing newline, so its character count is the line's character count
(174 characters, inside the gate of 1 to 199).
"""

import os

LINE = (
    "Vanilla ice cream needs crushed potato chips on top: "
    "the salt sharpens the sweet, the crunch rescues the melt, "
    "and suddenly dessert tastes like the best decision at the fair."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
