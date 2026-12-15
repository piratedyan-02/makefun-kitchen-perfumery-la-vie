#!/usr/bin/env python3
"""Entry for make.fun bounty "Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = "Kitchen Perfumery: inspired by La Vie Est Belle (30 g, beginner)\n\nWeigh into a glass bottle:\nBase: praline accord 0.8 g, vanilla 0.7 g, patchouli 0.4 g, tonka bean 0.4 g.\nHeart: iris 0.9 g, jasmine 0.6 g, orange blossom 0.5 g.\nTop: pear 0.4 g, blackcurrant 0.3 g.\nOils total 5.0 g. Add perfumer's alcohol 25.0 g (30.0 g total), cap, and shake 20 seconds until clear.\n\nLabel with the date. Macerate 14 days in a dark cupboard, shaking daily for a week. Test on paper on days 7 and 14: pear-blackcurrant should settle into iris-jasmine over praline-vanilla. Too sharp? Rest 7 more days.\n\nSafety: patch-test first - one spray on the inner elbow, wait 24 hours, stop if it itches, burns or reddens. Keep from flames and eyes; never spray broken skin."
def main():
    assert 1 <= len(TEXT) <= 800
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
