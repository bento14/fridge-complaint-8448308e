#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 280
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The complaint is a small domestic hypocrisy the fridge watches every
week: the good cheese is saved for imaginary guests, while the owner
eats shredded cheese straight from the bag over the open door. The
fridge's voice is in "my open door"; the payoff lands on the last
four words, an animal with adult bills.
"""

import os
import sys

MAX_CHARS = 280

# The line in its three beats: the saved cheese, the bag, the raccoon.
# Revised on the second pass: the first draft had the owner merely
# eating shredded cheese "over my open door"; adding "straight from
# the bag" made the human behaviour specific enough to picture, and
# "save" replaced "keep" because saving-for-guests is the hypocrisy
# the fridge is actually complaining about. "Raccoon with a mortgage"
# survived every cut: it is the laugh, and it is last.
GUESTS = "You save the good cheese for guests who never come"
BAG = "then eat shredded cheese straight from the bag over my open door"
RACCOON = "like a raccoon with a mortgage."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s, %s %s" % (GUESTS, BAG, RACCOON)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_gate(line):
    """Mirror the sealed gate: UTF-8, 1..280 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line is %d chars, gate is 1..%d"
                         % (len(line), MAX_CHARS))
    line.encode("utf-8")  # raises if not encodable
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main():
    line = build_line()
    check_gate(line)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
