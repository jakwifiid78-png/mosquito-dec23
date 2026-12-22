#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Reasoning: the brief demands time, room place and bite spot in at most
100 characters, and punishes template lines. So the mosquito speaks
like a smug reviewer: 3:07 a.m. (oddly precise, not a round 3:00),
behind the left curtain (a real hiding place), and the ankle the duvet
left out "like a buffet sign" -- blaming the victim's own bedding for
advertising the meal. 96 characters, one line, no explanation.
"""
import os

# Structure: time and hiding place first, bite spot and blame last.
LINE = (
    "3:07 a.m., behind your left curtain: I bit your ankle, "
    "left out by the duvet like a buffet sign."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
