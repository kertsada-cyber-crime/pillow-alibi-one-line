"""The Pillow's Alibi: One Funny Line.

Writes one funny line, spoken by a pillow defending itself for
making its owner late, to /output/entry.txt.

Stdlib only. Deterministic: the same line on every run.
"""

import os

LINE = (
    "I didn't make you late \u2014 you grabbed me at 2 a.m., "
    "drooled on me, and wouldn't let go. I was the hostage here."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check from the bounty rules: 1 to 160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, "line outside the 1-160 character gate"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
