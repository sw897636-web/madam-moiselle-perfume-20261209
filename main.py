#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume - make.fun bounty entry.

Writes one short DIY perfume recipe (at most 280 characters) to
/output/entry.txt. The recipe is built from a multi-line template and
joined with single spaces.
"""

import os

RECIPE = (
    "Drops. Sunny top: 6 orange, 3 mandarin, 3 bergamot FCF, 2 orange blossom; "
    "rosy heart: 5 Turkish rose, 3 jasmine, 2 ylang ylang, 1 mimosa; "
    "warm base: 4 patchouli, 3 white musk, 2 vanilla, 2 vetiver, 1 tonka, "
    "1 opoponax. +8ml ethanol, 4wk dark, filter. Gloves, patch test, no flame."
)

assert 1 <= len(RECIPE) <= 280, "recipe is %d chars" % len(RECIPE)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
