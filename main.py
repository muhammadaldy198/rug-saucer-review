# SPDX-License-Identifier: MIT
import os

# Physical consequence, never meta or digital: watered 3 of 52 weeks
# in hallway light, the plant grew through the drain hole into the
# owner's rug. The appraisal status lands last: eviction.
LINE = (
    "Annual review: watered 3 of 52 weeks, hallway light, so I grew "
    "through the drain hole into your rug. Rating: eviction."
)


def main():
    # Gate: UTF-8 text, one line, 1-200 characters, not only white space.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
