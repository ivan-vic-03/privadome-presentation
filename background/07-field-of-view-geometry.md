# Field-of-view geometry

Slides: [9 worked example](../slides/pages/09-pdmpc-example.md). Script: [`scripts/check_geometry.py`](../scripts/check_geometry.py).

## 1. What it is

- **Angle of view.** For a lens of focal length f and a sensor of dimension d, the half angle of view is θ = arctan(d / 2f). The paper cites this "well-known formula" to McCollough (1893) (p. 33, ref. [64]). The full angle is 2θ.
- **Equirectangular (equidistant cylindrical) projection** (Snyder 1987, eqs. 12-1 and 12-2): x = R(λ − λ0) cos φ1, y = Rφ.
  - Near a point it turns latitude and longitude into a flat x/y plane.
  - Error against the haversine distance: below 0.03% up to about 14 km (script).
- **Angle between heading and target.** φ = arccos(D·C / (|D| |C|)), where
  - D is the drone's displacement over a short interval δ (direction of motion);
  - C is the vector from the drone to the citizen;
  - D·C = X_D X_C + Y_D Y_C is the dot product: positive when the citizen is ahead of the drone, negative when behind.
- **Degrees to metres.** 0.001° of latitude ≈ 111 m (USNA table, archived).

## 2. How Privadome uses it

- Algorithm 1 (p. 34):
  1. reject drones farther than a vicinity radius;
  2. build D and C with `Vectorize` (equirectangular, origin at the drone);
  3. shortlist the drone if φ ≤ θ.
- The camera is assumed fixed and forward-facing. A gimbal adds an angle α that the drone reports (p. 34).
- In MPC, the distance is replaced by thresholds on latitude and longitude differences: 6 gates instead of 284 for haversine (p. 35).
- The worked example on slide 9 uses the radius for Algorithm 1 (111 m) and the thresholds for Algorithm 2 (0.001°); the three citizens get the same answer from both (script).

## 3. Limitations and open points

- Only the horizontal angle is tested. The vertical test φ_v = arctan(h / Dist) < θ is omitted on purpose (p. 33):
  - a citizen near the drone is assumed to be filmed on its approach anyway;
  - the test needs a division and an arctan, which are expensive in MPC.
- Absolute or signed coordinate differences are not specified. With signed differences, as in the artifact, the vicinity test is one-sided (script: the "to the side" citizen, 249 m away, passes it).
- `Vectorize` leaves the differences in degrees. X and Y share the factor, so φ is unchanged.
- Accuracy depends on GPS: 19 of 20 field trials correct with a Samsung M31 and a fixed camera in place of the drone (p. 37).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Is θ the full or the half angle of view? | p. 33; script output |
| Why approximate distance with coordinate differences? | p. 35 |
| What caused the one misclassification in the field trial? | p. 37 |

## 5. References

`pillai2024privadome` (§3.1), `snyder1987pp1395`, `usna-equivalents`.
