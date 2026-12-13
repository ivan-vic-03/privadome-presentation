#!/usr/bin/env python3
"""The authors' published code: what its runs show (analysis/artifact-review.md).

Own analysis, not a result of the paper. RUN_LOG holds the output of the authors' programs, recorded on
2026-12-12 by scripts/artifact/run.py (Docker, both parties on one PC). This script needs no Docker: it
1. checks that the formulas read in the code give exactly the recorded outputs;
2. computes what each party can deduce from those outputs, and the other numbers of the review.
Assumption, stated where used: masks below 32, the largest that phase 2 can encode (1000 x mask < 2^15).
"""
from __future__ import annotations

import hashlib
import math
import random
import sys

RUN_LOG = """
TRAFFIC phase1 100 0.479 0.479
TRAFFIC phase2 100 0.264 0.338
TRAFFIC phase1 200 0.923 0.923
TRAFFIC phase2 200 0.494 0.642
TRAFFIC phase1 500 2.256 2.256
TRAFFIC phase2 500 1.183 1.553
TRAFFIC phase1 1000 4.479 4.479
TRAFFIC phase2 1000 2.331 3.071
PHASE1 0 0 1267204096 2205417472 4231009606 777034
PHASE1 0 1 1073741824 1073741824 1953731 294945
PHASE1 0 2 3489660928 2684354560 147456 641925
PHASE1 1 0 1267204096 2205417472 4231009606 777034
PHASE1 1 1 1073741824 1073741824 1953731 294945
PHASE1 1 2 3489660928 2684354560 147456 641925
PHASE2 unmasked 0 0 429490176 3 1726339940
PHASE2 readme 0 0 800063488 3 1477403236
NEGATIVE unrecognised option '-73.9'
GC original 100 37.084 0.570
GC original 1000 370.761 5.664
GC products 100 70.172 0.570
GC products 1000 701.641 5.664
ANGLE original_print 0 -nan
ANGLE products_print 0 150.3
ANGLE products_print 1 150.3
ANGLE products_print 2 150.3
ANGLE products_print 3 150.3
BLUR switches 120 message_bytes 4056 zero_bytes 36000 of 230400 interior_value 132 uniform 1
BOUNDS 20x96 bytes_written_past_the_message 0
BOUNDS 64x96 bytes_written_past_the_message 4045
HASH a e83dafbcd17fe679cec05c9f674d33f1d5de379bccf10f77fda4140a8fc9ddf7 17880 35288
HASH b e83dafbcd17fe679cec05c9f674d33f1d5de379bccf10f77fda4140a8fc9ddf7 17880 35288
"""

ONE, RING = 1 << 16, 1 << 32                       # fixed-point unit, ring size
METRES = 111_000                                   # per degree of latitude (paper p. 35)
MAX_MASK = 32

# Inputs of the recorded run (scripts/artifact/motion.sh): invented coordinates, drones 2.2 km, 70 m and 5 km away.
CITIZEN, VICINITY = (12.9716, 77.5946), 0.001
DRONES = [(12.9850, 77.6100), (12.9711, 77.5942), (12.9266, 77.5946)]
CITIZEN_MASKS = [2.5, 1.5, 3.25]                   # used for both coordinates
AUTHORITY_MASKS = [(7.31, 11.87), (3.5, 4.5), (2.25, 9.75)]

rng = random.Random(20261212)
results: list[bool] = []


def report(ok: bool, text: str) -> None:
    results.append(ok)
    print(f"  {'ok  ' if ok else 'FAIL'} {text}")


def enc(x: float) -> int:
    """MOTION2NX fixed_point::encode: lround(x * 2^16) in uint32."""
    return int(math.copysign(math.floor(abs(x) * ONE + 0.5), x)) % RING


def signed(v: int) -> int:
    return v - RING if v >= RING // 2 else v


def rows(tag: str) -> list[list[str]]:
    return [ln.split()[1:] for ln in RUN_LOG.splitlines() if ln.startswith(tag + " ")]


def phase1(citizen, drone, cm: float, am) -> tuple[int, int, int, int]:
    """privadome.cpp l. 62-93: NearbyLat, NearbyLong, x_2, y_2, all revealed to both parties."""
    (xc, yc), (xr, yr), vic = map(enc, citizen), map(enc, drone), enc(VICINITY)
    cosine = enc(math.cos(drone[0] * (3.14 / 180)))
    return ((xr - xc - vic) * enc(cm) * enc(am[0]) % RING, (yr - yc - vic) * enc(cm) * enc(am[1]) % RING,
            ((yc - yr) * cosine + enc(am[0])) % RING, (xc - xr + enc(am[1])) % RING)


def authority_finds_citizen(out, drone, am) -> tuple[float, float]:
    """Uses only the authority's inputs and the outputs (longitude: x_2 wraps every degree, enough within a city)."""
    cosine = math.cos(drone[0] * (3.14 / 180))
    return (signed(out[3]) / ONE - am[1] + drone[0],
            signed((out[2] - enc(am[0])) % RING) / RING / cosine + drone[1])


def citizen_finds_drone(out, citizen, cm: float) -> set[tuple[int, int]]:
    """Uses only the citizen's inputs and the outputs; returns (drone - citizen) candidates in units of 2^-16 degree."""
    near_lat, near_long, x2, y2 = out
    found, vic, mask = set(), enc(VICINITY), enc(cm)
    start = signed(x2) // enc(math.cos(citizen[0] * (3.14 / 180)))
    for dy in range(start - MAX_MASK - 3, start + 4):      # Y_c - Y_r: the mask moves x_2 by at most 32 units
        factor = (-dy - vic) * mask % RING                  # NearbyLong = factor * mask_y mod 2^32
        g = math.gcd(factor, RING)
        if not factor or near_long % g:
            continue
        step = RING // g
        first = near_long // g * pow(factor // g, -1, step) % step
        for mask_y in range(first, MAX_MASK * ONE + 1, step):
            dx = signed((mask_y - y2) % RING)               # X_r - X_c
            if abs(dx) >= ONE:
                continue
            cosine = enc(math.cos((citizen[0] + dx / ONE) * (3.14 / 180)))
            mask_x = (x2 - dy * cosine) % RING
            if 0 < mask_x <= MAX_MASK * ONE and (dx - vic) * mask * mask_x % RING == near_lat:
                found.add((dx, -dy))
    return found


def check_phase1() -> None:
    print("Phase 1 (R1-R5, R16)")
    recorded = {(int(p), int(i)): tuple(map(int, v)) for p, i, *v in rows("PHASE1")}
    outs = [phase1(CITIZEN, d, c, a) for d, c, a in zip(DRONES, CITIZEN_MASKS, AUTHORITY_MASKS)]
    report(all(recorded[p, i] == outs[i] for p in (0, 1) for i in range(3)),
           "the formulas give the recorded outputs exactly, and both parties received the same values")

    found = [authority_finds_citizen(o, d, a) for o, d, a in zip(outs, DRONES, AUTHORITY_MASKS)]
    worst = max(METRES * math.dist(f, CITIZEN) for f in found)
    report(worst < 5, f"the authority computes the citizen's position as {found[0][0]:.4f}, {found[0][1]:.4f} "
                      f"(worst error over the 3 drones: {worst:.1f} m)")

    print(f"       a mask r moves x_2 by r/65536 degrees: at most {MAX_MASK / ONE * METRES:.0f} m for r = {MAX_MASK}")
    hits = [citizen_finds_drone(o, CITIZEN, c) == {(enc(d[0]) - enc(CITIZEN[0]), enc(d[1]) - enc(CITIZEN[1]))}
            for o, d, c in zip(outs, DRONES, CITIZEN_MASKS)]
    unit = METRES / ONE
    report(all(hits), f"the citizen computes the position of all 3 drones, near or not (resolution {unit:.1f} m)")
    n = unique = 0
    for _ in range(2000):
        d = tuple(x + rng.uniform(-0.1, 0.1) for x in CITIZEN)
        cm, am = rng.uniform(0.01, MAX_MASK), (rng.uniform(0.01, MAX_MASK), rng.uniform(0.01, MAX_MASK))
        n += 1
        unique += citizen_finds_drone(phase1(CITIZEN, d, cm, am), CITIZEN, cm) == \
            {(enc(d[0]) - enc(CITIZEN[0]), enc(d[1]) - enc(CITIZEN[1]))}
    report(unique / n > 0.99, f"the same for {100 * unique / n:.1f}% of {n} random drones within 0.1 degrees, random masks below 32")

    print("Vicinity test (R2, R3)")
    near = [signed(o[0]) <= 0 and signed(o[1]) <= 0 for o in outs]
    away = [METRES * math.hypot(d[0] - CITIZEN[0], (d[1] - CITIZEN[1]) * math.cos(math.radians(CITIZEN[0]))) for d in DRONES]
    print("  distances in the recorded run: " + ", ".join(f"{a:.0f} m" for a in away))
    report(near == [False, False, True], "recorded run: the drone 70 m away counts as far, the one 5 km away as near")
    right = total = 0
    zeros = set()
    for _ in range(20000):
        d = (CITIZEN[0] + rng.uniform(-0.05, 0.05), CITIZEN[1])
        masks = rng.uniform(0.5, 30), (rng.uniform(0.5, 30), 1)
        total += 1
        right += (signed(phase1(CITIZEN, d, *masks)[0]) <= 0) == (enc(d[0]) - enc(CITIZEN[0]) <= enc(VICINITY))
        zeros.add(phase1(CITIZEN, d, rng.randint(1, 30), (rng.randint(1, 30), 1))[0])
    report(0.48 < right / total < 0.52, f"sign of NearbyLat right for {100 * right / total:.1f}% of {total} random drones: a coin toss")
    report(zeros == {0}, "with whole-number masks NearbyLat is always 0, so every drone passes")


def check_phase2() -> None:
    print("Phase 2 (R7, R17)")
    start, end = DRONES[1], (12.9713, 77.5942)
    cos0 = math.cos(start[0] * (3.14 / 180))
    d_vec = ((end[1] - start[1]) * cos0, end[0] - start[0])
    recorded = {r[0]: tuple(map(int, r[3:])) for r in rows("PHASE2")}
    cosines = {}
    for use, x2, y2, masks in (("unmasked", 0.0003898, 0.0005, (0, 0)), ("readme", 0.00044320, 4.5005, (3.5, 4.5))):
        x1, y1 = (enc(1000 * v) for v in d_vec)
        den1 = enc(1000 * (d_vec[0] ** 2 + d_vec[1] ** 2))
        cx, cy = enc(1000 * x2) - enc(masks[0]), enc(1000 * y2) - enc(masks[1])   # l. 50-51: mask not multiplied by 1000
        out = ((x1 * cx + y1 * cy) % RING, den1, (cx * cx + cy * cy) % RING)
        report(out == recorded[use], f"{use}: the formulas give the recorded outputs exactly")
        dot, d2, c2 = signed(out[0]) / RING, out[1] / ONE * 1000, out[2] / RING    # all in units of (0.001 degree)^2
        cosines[use] = dot / math.sqrt(d2 * c2)
    true = math.degrees(math.acos(0.2 * 0.5 / (0.2 * math.hypot(0.3898, 0.5))))
    report(abs(math.degrees(math.acos(cosines["unmasked"])) - true) < 6,
           f"without masks: angle {math.degrees(math.acos(cosines['unmasked'])):.1f} degrees, true value {true:.1f}")
    report(cosines["readme"] > 1, f"as the README says (phase 1 outputs, same masks): cos(phi) = {cosines['readme']:.2f}, impossible")
    move = math.sqrt(0.5 / ONE / 1000) * METRES
    report(enc(1000 * (0.99 * move / METRES) ** 2) == 0, f"|D|^2 is stored as 0 if the drone moved less than {move:.1f} m: division by zero")
    report(rows("NEGATIVE") != [], "a negative coordinate inside a list is refused as an unknown option (R18)")


def check_traffic() -> None:
    print("Traffic (R20), MB = 10^6 bytes; the program prints MiB")
    mib = 1.048576
    log = {(r[0], int(r[1])): (float(r[2]), float(r[3])) for r in rows("TRAFFIC")}
    for n, paper in ((100, 0.69), (200, 1.34), (500, 3.31), (1000, 6.59)):
        down, up = (mib * (log["phase1", n][k] + log["phase2", n][k]) for k in (0, 1))
        print(f"       n = {n:4}: authority to citizen {down:5.2f}, citizen to authority {up:5.2f}, both {down + up:5.2f}; Fig. 3: {paper}")
    report(1 < down / paper < 1.2 and 2 < (down + up) / paper < 2.5,
           f"n = 1000: one direction is {down / paper:.2f} times the paper's figure, both are {(down + up) / paper:.2f} times")
    print(f"       one query every 5 minutes: {12 * paper:.0f} MB/hour in the paper (p. 37), {12 * (down + up):.0f} counting both directions")


def check_garbled_circuit() -> None:
    print("Garbled circuit (R10, R21)")
    gc = {(r[0], int(r[1])): float(r[2]) for r in rows("GC")}
    published, products = gc["original", 1000], gc["products", 1000]
    report(abs(products / 685 - 1) < 0.03 < abs(published / 685 - 1),
           f"n = 1000: {published:.0f} MB as published, {products:.0f} MB with Algorithm 3's products; the paper says 685 (p. 35)")
    angles = [r[2] for r in rows("ANGLE") if r[0] == "products_print"]
    report(len(angles) == 4 and len(set(angles)) == 1, f"four different drones, one angle ({angles[0]} degrees): the last drone's values serve all")


def check_drone_side() -> None:
    print("Drone side (R15, R24-R26, R30)")
    blur = rows("BLUR")[0]
    rows_in_block, cols = 2000 // 96, 96 // 3
    border = 1 - (rows_in_block - 2) * (cols - 2) / (rows_in_block * cols)
    report(abs(int(blur[5]) / int(blur[7]) - border) < 1e-9, f"blur: {100 * border:.1f}% of the pixels (block borders) are never written")
    report(int(blur[9]) == 9 * 100 % 256, f"blur: uniform grey 100 becomes {blur[9]} = 9 x 100 mod 256; a box blur returns 100")
    report(rows("BOUNDS")[0][-1] == "0", "a 20 x 96 block stays inside the message")
    # rng_srv.c l. 46-86: the last byte written is array[(h - 2) * w + j + 2], for the last j that passes the test of l. 49
    h, w = 64, 96
    last = (h - 2) * w + max(j for j in range(0, w, 3) if j >= 3 and j + 4 < w) + 2
    report(last + 1 - 2000 == int(rows("BOUNDS")[1][-1]), f"a {h} x {w} block is written up to byte {last + 1} of a 2000-byte buffer")

    a = bytes(35288)
    b = a[:700] + b"X" + a[701:]
    every_other = [b"".join(f[i:i + 512] for i in range(0, len(f), 1024)) for f in (a, b)]
    digests = [hashlib.sha256(x).hexdigest() for x in every_other]
    report(digests == [r[1] for r in rows("HASH")] and digests[0] == digests[1] and hashlib.sha256(a).digest() != hashlib.sha256(b).digest(),
           f"kernel hash: {len(every_other[0])} of {len(a)} bytes are hashed; two files that differ at byte 700 get the same digest")
    print(f"       Fig. 6c: 250 frames in 16.643 s are {250 / 16.643:.1f} frames per second; the text says 30 (p. 39)")


def main() -> int:
    for check in (check_phase1, check_phase2, check_traffic, check_garbled_circuit, check_drone_side):
        check()
    print(f"\n{'all statements about the published code reproduced' if all(results) else 'a statement failed'}")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
