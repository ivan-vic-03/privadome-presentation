#!/usr/bin/env python3
"""Leakage demonstrations for PD-MPC (analysis/hypotheses.md, H1-H3).

Own analysis, not a result of the paper. Planar model: the equirectangular
projection of Algorithm 1 (paper p. 34), in metres; C = citizen - drone.
What each party sees is taken from the algorithms:
- Algorithm 2 (p. 35) reveals to the citizen, for every drone i,
  <Id_i, DotP_i = D_i . C_i, NormSquare_i = |D_i|^2 |C_i|^2, NearbyLat_i, NearbyLong_i>.
- Algorithm 4 (p. 46) reveals X_i + xa_i + xb_i to BOTH parties (line MFP11);
  each party knows only its own mask.
The paper says only that masks are drawn "from R+"; the distributions below
(uniform) are assumptions, stated where used.
"""

from __future__ import annotations

import math
import random
import sys

rng = random.Random(20261205)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def solve2(a11, a12, a21, a22, b1, b2):
    det = a11 * a22 - a12 * a21
    return ((b1 * a22 - a12 * b2) / det, (a11 * b2 - b1 * a21) / det)


def h1_trilateration() -> bool:
    """Three queries from chosen (possibly fake) locations, same location snapshot."""
    print("H1: drone position and heading from DotP and NormSquare")
    worst = 0.0
    for _ in range(1000):
        t = (rng.uniform(-5000, 5000), rng.uniform(-5000, 5000))   # drone, metres
        speed, delta = rng.uniform(5, 20), 1.0
        ang = rng.uniform(0, 2 * math.pi)
        d = (speed * delta * math.cos(ang), speed * delta * math.sin(ang))  # D vector
        queries = [(0.0, 0.0), (300.0, 0.0), (0.0, 300.0)]       # citizen's inputs
        seen = []
        for c in queries:
            cv = sub(c, t)
            seen.append((dot(d, cv), dot(d, d) * dot(cv, cv)))   # (DotP, NormSquare)
        # D . (c_k - c_1) = DotP_k - DotP_1, k = 2, 3
        e2, e3 = sub(queries[1], queries[0]), sub(queries[2], queries[0])
        d_hat = solve2(e2[0], e2[1], e3[0], e3[1], seen[1][0] - seen[0][0], seen[2][0] - seen[0][0])
        dist2 = [ns / dot(d_hat, d_hat) for _, ns in seen]       # |c_k - t|^2
        # |c_k - t|^2 - |c_1 - t|^2 is linear in t
        rows = []
        for k in (1, 2):
            ck, c1 = queries[k], queries[0]
            rows.append((2 * (c1[0] - ck[0]), 2 * (c1[1] - ck[1]),
                         dist2[k] - dist2[0] - dot(ck, ck) + dot(c1, c1)))
        t_hat = solve2(rows[0][0], rows[0][1], rows[1][0], rows[1][1], rows[0][2], rows[1][2])
        worst = max(worst, math.dist(t, t_hat), math.dist(d, d_hat))
    ok = worst < 1e-3
    print(f"  1000 random drones, 3 queries each: worst error {worst:.2e} m -> "
          f"{'exact recovery of position and velocity' if ok else 'FAILED'}")
    print("  with one query only, the citizen still gets cos(phi) and |D||C| for every drone;")
    print("  if the speed |D| is known or typical, |C| is the distance to every drone.")
    return ok


def h2_multiplicative() -> bool:
    """NearbyLat = (diff - LatVicinity) * c * r with c, r > 0."""
    print("\nH2: positive multiplicative masks keep the sign; the citizen chooses LatVicinity")
    diff = 0.0123456            # drone latitude minus citizen latitude, degrees (secret)
    lo, hi, queries = -0.1, 0.1, 0
    while hi - lo > 1e-7:       # binary search: each query reveals sign(diff - LatVicinity)
        mid = (lo + hi) / 2
        r = rng.uniform(0.5, 50.0)                  # any positive mask: assumption
        masked = (diff - mid) * 1.0 * r             # citizen sets its own mask c = 1
        queries += 1
        lo, hi = (mid, hi) if masked > 0 else (lo, mid)
    ok = abs((lo + hi) / 2 - diff) < 1e-7
    print(f"  {queries} queries locate the latitude difference to 1e-7 deg (~1 cm): "
          f"{(lo + hi) / 2:.7f} vs {diff:.7f}; each query does this for all n drones at once")
    print("  a zero difference gives exactly 0, whatever the masks")
    return ok


def h3_additive() -> bool:
    """Algorithm 4: the regulator sees X_i + xa_i (it removes its own xb_i)."""
    print("\nH3: additive masks of bounded range M, revealed for n drones")
    ok = True
    for n in (1, 10, 100, 1000):
        for m_range in (1e4, 1e6):                  # mask range in metres: assumption
            widths = []
            for _ in range(200):
                x_true = rng.uniform(-5000, 5000)   # citizen's coordinate relative to an origin
                lows, highs = [], []
                for _ in range(n):
                    offset = rng.uniform(-5000, 5000)   # drone coordinate, known to the regulator
                    seen = (x_true - offset) + rng.uniform(0, m_range)  # xa ~ U[0, M]
                    lows.append(seen - m_range + offset)
                    highs.append(seen + offset)
                lo, hi = max(lows), min(highs)
                ok &= lo <= x_true <= hi
                widths.append(hi - lo)
            mean = sum(widths) / len(widths)
            print(f"  n={n:5}, M={m_range:9.0f} m: citizen coordinate confined to {mean:10.1f} m "
                  f"(2M/(n+1) = {2 * m_range / (n + 1):10.1f} m)")
    print("  single value, two candidate coordinates V apart: statistical distance = V/M")
    for frac_bits in (0, 5, 10, 16):
        m_max = 2 ** (31 - frac_bits)               # signed 32-bit, values in metres
        print(f"  b={frac_bits:2}: largest mask ~ {m_max:13,} m, distance for V = 10 km: "
              f"{min(1.0, 1e4 / m_max):.1e}")
    return ok


def main() -> int:
    results = [h1_trilateration(), h2_multiplicative(), h3_additive()]
    print(f"\n{'all demonstrations behaved as stated' if all(results) else 'a demonstration failed'}")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
