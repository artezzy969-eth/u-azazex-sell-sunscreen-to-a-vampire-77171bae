"""Sell Sunscreen to a Vampire — one line.

Writes the entry line to <output>/entry.txt, where <output> is
MAKEFUN_OUTPUT_DIR when set, otherwise /output. Deterministic:
the same bytes on every run.
"""

import os

LINE = (
    "He RSVP'd yes to a beach wedding in July \u2014 one coat of this, "
    "and he's the only guest who won't burst into flames during the vows."
)


def main() -> None:
    # The bounty requires exactly one line of 1-199 characters.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
