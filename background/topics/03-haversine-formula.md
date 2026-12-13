# Haversine's formula (`[87]`)

Sinnott, *Virtues of the Haversine*, Sky and Telescope 68(2), 1984. Cited by Privadome on p. 35.
Read first: [field-of-view geometry](../07-field-of-view-geometry.md).
Slides: [9 worked example](../../slides/pages/09-pdmpc-example.md), [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md). Script: [`check_geometry.py`](../../scripts/check_geometry.py).

## 1. Overview

A GPS position is a pair of angles: latitude φ and longitude λ. The distance between two positions is the length of an arc on the Earth's surface.
Haversine's formula computes it on a sphere, and stays precise when the two points are close, as a drone and a citizen are.

## 2. How it works

The haversine of an angle is hav(x) = sin²(x/2). For two points with differences Δφ and Δλ, and Earth's radius R:

$$a = \sin^2\!\left(\frac{\Delta\phi}{2}\right) + \cos\phi_1 \cos\phi_2 \sin^2\!\left(\frac{\Delta\lambda}{2}\right), \qquad d = 2R \arcsin\sqrt{a}$$

**Why not the simpler law of cosines?** That formula takes the arccos of a number very close to 1 when the points are near. At 100 m the cosine is 0.999999999877 (`scripts/check_numbers.py`), and rounding destroys the significant digits. The haversine works with numbers close to 0, where no digits are lost. Vincenty's method, on an ellipsoid, is more precise and "even more expensive" (p. 35).

## 3. Role in Privadome

Algorithm 1 uses the distance to discard far drones (line 1, p. 34). Inside MPC the formula is too expensive: sine, cosine, square root and arcsine would all have to run on secret values.
Algorithm 2 replaces it (p. 35):

| Distance test | Cost in MOTION, per distance (p. 35) | Shape of the area |
|---|---|---|
| Haversine ≤ radius | 284 gates, 179.9 KB | circle |
| Latitude and longitude differences ≤ two thresholds | 6 gates, 0.239 KB | rectangle |

The traffic falls by a factor of 753 (`scripts/check_numbers.py`). For 1000 drones, Haversine alone would take about 180 MB per query.
The thresholds are easy to choose: 0.001° of latitude is about 111 m (p. 35, ref. [55]).

The angle test needs vectors, not distances. It uses the equirectangular projection, which differs from Haversine by less than 0.03% up to about 14 km (script). Its only cosine depends on the drone's latitude.

## 4. Limitations

- A rectangle is not a circle: its corners are 1.41 times farther than its sides.
- A degree of longitude is shorter than a degree of latitude by the cosine of the latitude: half as long at 60°. The citizen should widen `LongVicinity` accordingly.
- The test needs the absolute difference, and the paper does not say how to get it ([errata](../../analysis/paper-errata.md) A2).

## 5. References

`sinnott1984haversine`, `vincenty1975geodesics`, `snyder1987pp1395`, `usna-equivalents`, `pillai2024privadome`.
