"""What the smart fridge drops in the group chat at 2 AM.

Fourth opening, same cold glow, same untouched leftovers. The fridge
has watched the whole performance and still cannot name the snack
anyone came for, so the rice takes legal action instead.
"""

import os

REQUIRED = ["2 AM", "fourth opening", "leftover rice", "restraining order"]

LINE = (
    "2 AM, fourth opening: the leftover rice has filed a restraining "
    "order, the cheese turned its label to the wall, and I still "
    "don't know what you came for."
)


def check(line):
    assert 1 <= len(line) <= 180, len(line)
    for phrase in REQUIRED:
        assert phrase in line, phrase
    assert line.endswith("what you came for.")
    return len(line)


def main():
    count = check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(count, "characters")
    print(LINE)


if __name__ == "__main__":
    main()
