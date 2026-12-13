#!/usr/bin/env python3
"""Recompute the derived numbers that the paper states in its text.

Inputs are quoted from the paper (printed page in the comments).
Each line compares a recomputed value with the value the paper prints:
  OK    the paper's value matches (within its rounding);
  DIFF  the paper's value differs; the difference is recorded in
        analysis/paper-errata.md and is expected here;
  INFO  a derived figure the paper does not print, for the talk.
The script exits with 1 only if a result changes from its expected status.
"""

from __future__ import annotations

import math
import sys

unexpected = 0


def check(label: str, computed: float, stated: float, tol: float, expect_diff: bool = False) -> None:
    global unexpected
    matches = abs(computed - stated) <= tol
    status = "OK  " if matches else "DIFF"
    if matches == expect_diff:
        unexpected += 1
        status += " (unexpected)"
    print(f"{status} {label}: computed {computed:.4g}, paper {stated:g}")


def info(label: str, value: str) -> None:
    print(f"INFO {label}: {value}")


# Fig. 3 (p. 36): MB per query versus number of drones.
fig3 = {100: 0.69, 200: 1.34, 500: 3.31, 1000: 6.59, 2000: 13.14, 10_000: 65.60}
info("KB per drone per query", ", ".join(f"n={n}: {mb / n * 1000:.2f}" for n, mb in fig3.items()))

# p. 37: one query every 5 minutes with n = 1000.
mb_per_hour = fig3[1000] * 12
check("MB per hour at one query every 5 min", mb_per_hour, 79, 0.5)
youtube = 300e3 * 3600 / 8 / 1e6
check("YouTube 426x240 at 300 kbit/s, MB per hour", youtube, 135, 0.01)
info("PD-MPC / YouTube ('about half')", f"{mb_per_hour / youtube:.2f}")
check("mAh per hour at 0.96 mAh/MB", mb_per_hour * 0.96, 76, 0.5)
check("% of a 6000 mAh battery per hour", 76 / 6000 * 100, 1.2, 0.05, expect_diff=True)

# p. 34: 16,667 flights per hour over Paris (~100 km^2), "under two ... over a fixed 100m2 area".
per_km2 = 16_667 / 100
info("flights per hour, uniform density", f"{per_km2 * 100e-6:.3f} over 100 m^2, "
     f"{per_km2 * 0.01:.2f} over (100 m)^2; 'under two' is tight only for (100 m)^2")

# p. 35, p. 44: circuit and traffic sizes (ratios are not printed by the paper).
info("GC 685 MB / secret sharing 6.5 MB", f"{685 / 6.5:.0f}x (paper quotes GC as '10-100x' larger)")
info("early termination 21.5 MB -> 45.1 KB", f"{21.5e3 / 45.1:.0f}x less per iteration")
info("1-drone 45.1 KB vs n=1000 6.59 KB/drone", f"{45.1 / (fig3[1000] * 1000 / 1000):.1f}x lower per drone when batched")
# Least-squares line through Fig. 3: fixed traffic per query plus traffic per drone (own analysis).
mean_n, mean_kb = sum(fig3) / len(fig3), sum(fig3.values()) * 1000 / len(fig3)
slope = (sum((n - mean_n) * (mb * 1000 - mean_kb) for n, mb in fig3.items())
         / sum((n - mean_n) ** 2 for n in fig3))
fixed = mean_kb - slope * mean_n
info("Fig. 3 as fixed + per-drone traffic", f"{fixed:.0f} KB + {slope:.2f} KB per drone, "
     f"so {fixed + slope:.0f} KB for one drone (paper: 45.1 KB for one iteration)")
info("Boolean comparison 104.7 MB / Algorithm 2 6.59 MB", f"{104.7 / 6.59:.1f}x")
info("Haversine 179.9 KB / coordinate difference 0.239 KB", f"{179.9 / 0.239:.0f}x")
# Why the law of cosines fails for near points (background/topics/03-haversine-formula.md).
info("cos(100 m / Earth radius)", f"{math.cos(100 / 6_371_000):.12f}")

# Worked multiplication triple modulo 16 (background/topics/12-gmw-protocol.md).
x, y, a, b = 3, 5, 7, 2
c, d, e = a * b, (x - a) % 16, (y - b) % 16
product = (c + e * x + d * y - d * e) % 16
info("multiplication triple, 3 * 5 mod 16", f"opened d = {d}, e = {e}; result {product}, expected {x * y % 16}")
unexpected += product != x * y % 16

# Fig. 6c (p. 39): PD-ROS overheads as printed percentages.
for label, base, new, stated, diff in (
    ("time", 16.643, 16.687, 0.26, False),
    ("CPU utilisation", 18.68, 31.82, 70.34, False),
    ("5V rail power", 4138.58, 4980.73, 20.34, False),
    ("SoC rail power", 1217.15, 1250.11, 2.71, False),
    ("CPU+GPU rail power", 744.22, 1502.87, 101.8, True),
):
    check(f"PD-ROS {label} increase %", (new - base) / base * 100, stated, 0.01, diff)
info("250 frames at 30 fps", f"{250 / 30:.2f} s of video; baseline run 16.643 s (not explained)")
info("cam2image launch with PD-ROS", f"{10.66 / 4.78:.2f}x (+{(10.66 - 4.78) / 4.78 * 100:.1f}%) the 4.78 s baseline")

# Fig. 4 (p. 37) versus the text "approximately 16 +/- 4 seconds" (n = 1000, WAN).
check("WAN mean latency n=1000 (s)", 16.33, 16, 0.5)
check("WAN std n=1000 (s)", 4.09, 4, 0.1)

# p. 37: accuracy.
check("accuracy (%)", 19 / 20 * 100, 95, 0)
info("the single error", "inside the field of view, classified outside: a false negative "
     "(the paper calls it a false positive)")

print(f"\n{'all results as expected' if not unexpected else f'{unexpected} unexpected result(s)'}")
sys.exit(1 if unexpected else 0)
