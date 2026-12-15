"""The Fridge Texts at 3AM — make.fun one-line entry.

Variants considered:
1. You opened me, stared, and left. The cheese saw everything.
2. 3 a.m. again: the milk expires Tuesday and so does my patience.

Picked the submitted line: dry, slightly needy, observant appliance;
a repeated act (fourth night running) plus one different demand at
the end, per the award lessons.
"""

import os

ENTRY = (
    "3:07 a.m. Fourth night running. The leftover rice and I would "
    "both like this relationship defined."
)
MAX_CHARS = 160


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in text, "entry must be plain UTF-8 text"
    # Revised after running: the 3:07 timestamp must stay, it proves
    # the fridge is texting at 3am rather than narrating later.
    assert text.startswith("3:07 a.m.")


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    return out_path


def main():
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
