#!/usr/bin/env python3
"""Madam Moiselle DIY perfume recipe entry.

Writes one short 'inspired by' recipe (276 characters, inside the
gate's 1-280 range) to /output/entry.txt.
"""

import os
from pathlib import Path

# Second-pass note: all 14 public notes appear; the proportions sum to a 20% EDP.
RECIPE = (
    "Madam Moiselle: 20% oils in alcohol. "
    "Top 25%: orange, mandarin, bergamot, orange blossom. "
    "Heart 45%: Turkish rose, jasmine, ylang ylang, mimosa. "
    "Base 30%: patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4 wks, rest 1 wk. "
    "Patch-test 24h; bergamot phototoxic."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 280, f"recipe is {len(text)} characters"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
