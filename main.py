"""The Fridge Texts at 3AM — make.fun entry.

Variants considered:
1. You opened me, stared, and left. The cheese saw everything.
2. 3 a.m. again: the milk expires Tuesday and so does my patience.

Picked the submitted text: one concrete detail, one turn, ends on an
image/action rather than stating a theme (award-lessons rule).
"""

import os

# Revised after first draft: tightened wording and checked the exact
# character cap from the kit rules before packaging.
ENTRY = '3:07 a.m. Fourth night running. The leftover rice and I would both like this relationship defined.'
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in ENTRY, "entry must be plain UTF-8 text"  # revised: gate-proofing
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
