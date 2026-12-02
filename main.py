#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence - make.fun entry.

Writes one single-line product review of being an adult to
/output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
"""

import os

# Candidate reviews drafted and sparred against the judge brief:
# store-review voice, a specific adult truth, as few words as possible.
CANDIDATES = [
    "Two stars: nobody warned me the subscription was monthly bills, and the free trial was childhood.",
    "One star: ordered freedom, received rent, laundry, and a lifelong subscription to wondering where the money went.",
    "One star: adulthood is just deciding what's for dinner every night until you die.",
    "One star: adulthood is 90% resetting passwords and 10% nodding along while someone explains taxes.",
    "Two stars: the freedom is real, but so is getting genuinely excited about buying a new sponge.",
]

# Sparring result: the dinner line wins - it names the one decision
# every adult makes daily, in the sharpest store-review voice, and
# lands the whole joke in fourteen words with nothing to explain.
REVIEW = CANDIDATES[2]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
