#!/usr/bin/env python3
"""Contrast ratios of the deck's colours (WCAG 2.2, W3C Recommendation 12 December 2024:
definitions of relative luminance and contrast ratio).

Text must reach 4.5:1 (WCAG AA, success criterion 1.4.3); lines, bars and badges 3:1
(1.4.11, non-text contrast). AAA (7:1) is reported, not required: the talk is projected,
so higher is better. The colours are read from the files, so a change is caught here.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLIDES = ROOT / "slides"

# (foreground, background, use, minimum ratio)
PAIRS = [
    ("#111111", "#ffffff", "body text, lines, arrows", 4.5),
    ("#3a3a3a", "#ffffff", "muted text", 4.5),
    ("#333333", "#ffffff", "source line and slide number", 4.5),
    ("#1d4ed8", "#ffffff", "blue text: what Privadome adds", 4.5),
    ("#c2410c", "#ffffff", "orange text: threats and gaps", 4.5),
    ("#ffffff", "#1d4ed8", "white letters on blue badges", 4.5),
    ("#ffffff", "#c2410c", "white letters on orange badges", 4.5),
    ("#555555", "#ffffff", "muted diagram lines (solution view)", 3.0),
    ("#6b7280", "#ffffff", "grey bars", 3.0),
]
DECORATIVE = {
    "#e5e7eb": "camera cone fill, outlined in #111111",
    "#999999": "table rules, separators only",
}
# The highlighted (blue) bar differs from the grey ones mainly in hue (about 1.4:1),
# so it is also marked by a bold blue value label above it.


def luminance(hex_colour: str) -> float:
    rgb = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def colours_in_use() -> set[str]:
    found: set[str] = set()
    for path in SLIDES.rglob("*"):
        if path.suffix in {".vue", ".css", ".md"} and "node_modules" not in path.parts and "dist" not in path.parts:
            for m in re.findall(r"#[0-9a-fA-F]{6}\b", path.read_text()):
                found.add(m.lower())
    return found


def main() -> int:
    failed = 0
    for fg, bg, use, minimum in PAIRS:
        r = ratio(fg, bg)
        ok = r >= minimum
        failed += not ok
        aaa = "AAA" if r >= 7 else ("AA" if r >= 4.5 else ("3:1" if r >= 3 else "low"))
        print(f"{'ok  ' if ok else 'FAIL'} {fg} on {bg}  {r:5.2f}:1  {aaa:4}  (min {minimum}:1) {use}")
    known = {c for p in PAIRS for c in p[:2]} | set(DECORATIVE)
    unknown = sorted(colours_in_use() - known)
    for c in unknown:
        print(f"FAIL {c} is used in slides/ but not checked here")
    for c, why in DECORATIVE.items():
        print(f"info {c} decorative ({ratio(c, '#ffffff'):.2f}:1 on white): {why}")
    failed += len(unknown)
    print("all contrast checks passed" if not failed else f"{failed} contrast problem(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
