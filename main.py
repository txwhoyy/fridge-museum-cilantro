"""The fridge has kept count, and it has a complaint.

Writes exactly one deterministic line (138 characters with its line end,
well under the 280-character gate) to /output/entry.txt. Standard library
only, no randomness, so both grading runs produce identical bytes.
"""

import os

# Fourteen door openings, one ignored bunch of cilantro, zero museum tickets.
LINE = (
    "Fourteen openings since 9:47 p.m. and you still haven't taken the "
    "cilantro you bought on the 12th \u2014 I'm a fridge, not a museum "
    "for herbs."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" keeps the bytes identical on every platform and run.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
