"""The Funniest Thing Your Phone Would Say — entry program.

Writes one line in the phone's own voice to /output/entry.txt and
prints it.

The line: the phone has been dropped face-down on concrete for the
fourth time this week, yet it still unlocks with its owner's face —
and calls that not loyalty but a cry for help. One clear idea, the
phone's own feelings about how it is treated, a setup (loyalty) broken
by a turn the reader did not see coming but believes at once.
"""

import os

LINE = (
    "You dropped me face-down on concrete for the fourth time this "
    "week, and I still unlocked with your face: that is not loyalty, "
    "that is a cry for help."
)


def main() -> None:
    # Enforce the bounty gate in the program itself: one line, 1 to
    # 200 characters, not only white space. If the line ever drifts
    # past the cap, fail loudly instead of shipping an entry the
    # judge never sees.
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
