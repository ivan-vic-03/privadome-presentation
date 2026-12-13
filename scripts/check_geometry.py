#!/usr/bin/env python3
"""Field-of-view geometry of Algorithm 1 (paper p. 33-34) and the worked example of the talk.

- theta = arctan(d / 2f) (paper p. 33) is the HALF angle of view: the test
  phi <= theta compares it with the angle between heading D and citizen C.
- Vectorize (p. 34): X = R (lambda_t - lambda_o) cos(Gamma_o pi/180), Y = R (Gamma_t - Gamma_o).
  Both lines leave the coordinate differences in degrees, so X and Y share
  the factor pi/180 and the angle phi is the same as with radians
  (Snyder 1987, eqs. 12-1 and 12-2, uses radians).
The coordinates and camera values of the example are illustrative, not from the paper.
"""

from __future__ import annotations

import math
import random
import sys

R = 6_371_000.0  # mean Earth radius in metres (assumption of this script)


def vectorize(lat_o, lon_o, lat_t, lon_t, radians=True):
    k = math.pi / 180 if radians else 1.0
    return (R * (lon_t - lon_o) * k * math.cos(lat_o * math.pi / 180), R * (lat_t - lat_o) * k)


def angle(u, v):
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))


def haversine(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def main() -> int:
    ok = True
    # Camera: sensor dimension d = 6 mm, focal length f = 4 mm (illustrative).
    theta = math.degrees(math.atan(6 / (2 * 4)))
    print(f"theta = arctan(d/2f) = arctan(0.75) = {theta:.2f} deg (half angle); full view {2 * theta:.2f} deg")

    drone, drone_next = (41.9000, 12.5000), (41.9001, 12.5000)  # moving north
    citizens = {"in view": (41.9009, 12.5004), "behind": (41.8992, 12.5000), "to the side": (41.9002, 12.5030)}
    d_vec = vectorize(*drone, *drone_next)
    print(f"D = {d_vec[0]:.1f}, {d_vec[1]:.1f} m (heading north, {math.hypot(*d_vec):.1f} m per delta)")
    lat_vic = lon_vic = 0.001                                   # Algorithm 2; ~111 m (USNA table)
    radius = R * math.radians(0.001)                            # Algorithm 1: the same distance as a radius
    for name, c in citizens.items():
        c_vec = vectorize(*drone, *c)
        phi = angle(d_vec, c_vec)
        phi_deg_units = angle(vectorize(*drone, *drone_next, radians=False), vectorize(*drone, *c, radians=False))
        ok &= abs(phi - phi_deg_units) < 1e-9
        near = abs(c[0] - drone[0]) <= lat_vic and abs(c[1] - drone[1]) <= lon_vic
        # Algorithm 1, lines 1-2, gives the same answer for the three citizens of slide 9.
        ok &= (haversine(*drone, *c) <= radius) == near
        # Artifact (privadome.cpp l. 63-66, 72-73): signed drone - citizen difference, no abs.
        near_signed = (drone[0] - c[0]) - lat_vic <= 0 and (drone[1] - c[1]) - lon_vic <= 0
        print(f"  citizen {name:12}: C = ({c_vec[0]:7.1f}, {c_vec[1]:7.1f}) m, |C| = {math.hypot(*c_vec):6.1f} m, "
              f"phi = {phi:6.2f} deg, near = {near!s:5} (signed: {near_signed!s:5}), "
              f"shortlisted = {near and phi <= theta}")
    print(f"  Algorithm 1 with radius {radius:.1f} m: same near/far result for all three citizens = {ok}")

    # Equirectangular distance versus haversine at city scale.
    worst = 0.0
    for dlat, dlon in ((0.001, 0.001), (0.01, 0.01), (0.05, 0.05), (0.1, 0.1)):
        a, b = drone, (drone[0] + dlat, drone[1] + dlon)
        approx = math.hypot(*vectorize(*a, *b))
        exact = haversine(*a, *b)
        worst = max(worst, abs(approx - exact) / exact)
        print(f"  offset {dlat} deg: equirectangular {approx:9.2f} m, haversine {exact:9.2f} m")
    print(f"  worst relative error up to ~14 km: {worst:.1e}")
    ok &= worst < 1e-3

    # 0.001 degree of latitude in metres.
    print(f"0.001 deg of latitude = {R * math.radians(0.001):.1f} m (USNA table: 111 m)")

    # Own analysis: the cone test without arccos, square root or division, for 0 < theta < 90 deg:
    # phi <= theta  <=>  DotP >= 0 and DotP^2 >= cos^2(theta) * NormSquare.
    # Only products and comparisons are left, so the final bit could be computed inside the MPC.
    rng, differ = random.Random(20261213), 0
    for _ in range(100_000):
        d, c = [(rng.uniform(-500, 500), rng.uniform(-500, 500)) for _ in range(2)]
        half = rng.uniform(5, 85)
        dotp = d[0] * c[0] + d[1] * c[1]
        norm2 = (d[0] ** 2 + d[1] ** 2) * (c[0] ** 2 + c[1] ** 2)
        plain = dotp >= 0 and dotp ** 2 >= math.cos(math.radians(half)) ** 2 * norm2
        differ += plain != (angle(d, c) <= half)
    print(f"cone test with products and comparisons only: {differ} of 100000 random cases differ")
    ok &= differ == 0
    print("all geometry checks passed" if ok else "a geometry check failed")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
