# Field-of-view geometry

Slides: [9 worked example](../slides/pages/09-pdmpc-example.md). Script: [`scripts/check_geometry.py`](../scripts/check_geometry.py).

## 1. What it is

The question is: does the citizen fall inside the cone that the drone's camera sees?

- **Angle of view.** For a lens of focal length f and a sensor of size d, the half angle of view is θ = arctan(d / 2f). The paper cites this "well-known formula" to McCollough (1893) (p. 33, ref. [64]). The full angle is 2θ.
- **From coordinates to vectors.** The equirectangular projection turns latitude and longitude near a point into a flat plane: x = R(λ − λ0) cos φ1, y = Rφ (Snyder 1987, eqs. 12-1 and 12-2).
- **Angle between heading and citizen.** φ = arccos(D·C / (|D| |C|)), where
  - D is the drone's displacement over a short interval δ, its direction of motion;
  - C is the vector from the drone to the citizen;
  - D·C = X_D X_C + Y_D Y_C is the dot product: positive when the citizen is ahead of the drone, negative when behind.

## 2. How Privadome uses it

Algorithm 1 (p. 34), for one drone:
1. reject the drone if it is farther than the vicinity radius;
2. build D and C with `Vectorize`, the equirectangular projection with its origin at the drone;
3. the drone may film the citizen if φ ≤ θ.

The camera is assumed fixed and facing forward. With a gimbal, the drone also reports its pitch and yaw, and the angle α between heading and camera corrects φ (p. 34).

In MPC the distance is replaced by two thresholds, on the difference of latitude and of longitude (p. 35): see [Haversine's formula](topics/03-haversine-formula.md) for the reason and the cost.
The worked example on slide 9 uses a radius of 111 m for Algorithm 1 and 0.001° for Algorithm 2. The three citizens get the same answer from both (script).

## 3. Limitations and open points

- Only the horizontal angle is tested. The vertical test φ_v = arctan(h / Dist) < θ is left out on purpose (p. 33): a citizen near the drone is assumed to be filmed on its approach anyway, and the test needs a division and an arctan, which are expensive in MPC.
- The paper does not say whether the coordinate differences are signed or absolute. With signed differences the nearness test is one-sided ([errata](../analysis/paper-errata.md) A2).
- Accuracy depends on GPS: 19 of 20 field trials were correct, with a Samsung M31 and a fixed camera in place of the drone (p. 37).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Is θ the full or the half angle of view? | p. 33; script output |
| Why is the vertical angle ignored? | p. 33 |
| What caused the one misclassification in the field trial? | p. 37 |

## 5. References

`pillai2024privadome` (§3.1), `snyder1987pp1395`.
