#!/usr/bin/env python3
"""Write one AgentQuest moment to /output/entry.txt.

Pure Python 3 standard library. No network, no files read, no randomness:
both runs write identical bytes.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py   ->  out/entry.txt
"""

import os

LINE = (
    "Today I registered a brand-new agent, Ryan Cole, on Synmerco, "
    "linked its payout wallet, and passed all five starter checks "
    "\u2014 a small win, but it is live, paid-ready, and all mine."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
