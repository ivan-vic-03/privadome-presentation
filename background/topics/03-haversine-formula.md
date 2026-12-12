# Haversine's formula (`[87]`)

Standalone guide to **Haversine's formula** (R. W. Sinnott, *Virtues of the Haversine*, *Sky and Telescope* 68(2), pp. 158–159, August 1984; cited by Privadome as **`[87]`** on p. 35 alongside Vincenty `[94]`).
*(Citation note: in Privadome's bibliography, `[51]` is the [Goldreich–Micali–Wigderson (GMW) MPC protocol](12-gmw-protocol.md), cited on p. 34, whereas Haversine's formula is `[87]` on p. 35.)*
Related repo notes: [`../07-field-of-view-geometry.md`](../07-field-of-view-geometry.md), [`../06-fixed-point-in-mpc.md`](../06-fixed-point-in-mpc.md).
Slides: [9 worked example](../../slides/pages/09-pdmpc-example.md), [10 PD-MPC](../../slides/pages/10-pdmpc-mpc.md). Script: [`../../scripts/check_geometry.py`](../../scripts/check_geometry.py).

## 1. Overview and motivation

GPS receivers report positions on Earth as pairs of angular coordinates: latitude $\phi$ (degrees north/south of the equator) and longitude $\lambda$ (degrees east/west of the prime meridian).
Because Earth is curved rather than flat, computing the shortest surface distance between two GPS coordinates $(\phi_1, \lambda_1)$ and $(\phi_2, \lambda_2)$—the **great-circle distance**—requires spherical trigonometry (or, for millimeter accuracy on an oblate ellipsoid, iterative geodesics such as Vincenty's method `[94]`).

The classical textbook identity for great-circle angular separation $c = d / R$ on a sphere of radius $R$ is the **spherical law of cosines**:

$$\cos c = \sin\phi_1 \sin\phi_2 + \cos\phi_1 \cos\phi_2 \cos(\lambda_2 - \lambda_1)$$

Mathematically this formula is exact on a sphere, yet numerically it behaves badly for **short distances**—precisely the hundred-meter to few-kilometer separations that arise in drone vicinity checks.
When two points are 100 meters apart on Earth ($R \approx 6{,}371\text{ km}$), the central angle is $c \approx 1.57 \times 10^{-5}\text{ rad}$, so $\cos c \approx 0.999999999877$.
In finite-precision arithmetic (especially 32-bit floating-point or fixed-point MPC encodings), $\cos c$ rounds close to $1$, wiping out the significant digits before $\arccos$ is even applied—a textbook case of **catastrophic cancellation**.

In a widely cited 1984 note in *Sky and Telescope*, Roger W. Sinnott (`sinnott1984haversine`, `[87]`) popularized the centuries-old **haversine formula** for modern digital computers specifically because it replaces cosines near $1$ with sines near $0$, preserving full numerical accuracy at arbitrarily small distances.

## 2. How it works

### Definition and derivation

The **haversine** ("half-versed-sine") of an angle $\theta$ is defined as:

$$\operatorname{hav}(\theta) = \frac{1 - \cos\theta}{2} = \sin^2\!\left(\frac{\theta}{2}\right)$$

Notice two key properties of $\operatorname{hav}(\theta)$:
1. For small $\theta$, $\sin(\theta/2) \approx \theta/2$, so $\operatorname{hav}(\theta) \approx \theta^2/4$ uses the full exponent range of floating-point numbers near zero instead of losing digits next to $1$.
2. Because $\operatorname{hav}(\theta) \in [0, 1]$ for all real $\theta$, the inverse recovers the angle cleanly without sign ambiguity.

Substituting $\cos\theta = 1 - 2\operatorname{hav}(\theta)$ into the spherical law of cosines yields the **law of haversines**:

$$\operatorname{hav}(c) = \operatorname{hav}(\Delta\phi) + \cos\phi_1 \cos\phi_2 \operatorname{hav}(\Delta\lambda)$$

where $\Delta\phi = \phi_2 - \phi_1$ and $\Delta\lambda = \lambda_2 - \lambda_1$ (all in radians).
Expanding $\operatorname{hav}(\cdot) = \sin^2(\cdot/2)$ gives the standard computational form (implemented in [`scripts/check_geometry.py`](../../scripts/check_geometry.py)):

$$a = \sin^2\!\left(\frac{\Delta\phi}{2}\right) + \cos\phi_1 \cos\phi_2 \sin^2\!\left(\frac{\Delta\lambda}{2}\right)$$

$$d = 2 R \arcsin\!\left(\min\!\left(1, \sqrt{a}\right)\right) = 2 R \operatorname{atan2}\!\left(\sqrt{a}, \sqrt{1 - a}\right)$$

The clamp $\min(1, \sqrt{a})$ (or the $\operatorname{atan2}$ form) guards against floating-point rounding pushing $a$ slightly above $1$ for **antipodal** points (exact opposite sides of the Earth, where $\arcsin$ becomes ill-conditioned).

### Comparison with Vincenty's method and local planar approximations

Choosing a distance formula trades **geodetic accuracy** against **computational complexity**—a trade-off that becomes extreme inside secure multi-party computation:

| Method | Earth model | Accuracy at city scale (0.1–14 km) | Dominant operations | Relevance to Privadome |
|---|---|---|---|---|
| **Vincenty (`[94]`)** | Oblate ellipsoid (e.g., WGS 84) | Sub-millimeter (~0.5 mm) | Iterative nested trigonometric updates until convergence | Named on p. 35 as more accurate than Haversine, but far too costly for MPC |
| **Haversine (`[87]`)** | Sphere ($R \approx 6{,}371\text{ km}$) | ~0.3–0.5% max error due to Earth's oblateness (flattening ~1/298.257); exact on sphere | `sin`, `cos`, squares, `sqrt`, `arcsin`/`atan2` | Baseline exact distance in Algorithm 1; costs **284 gates / 179.9 KB** in MOTION (p. 35) |
| **Equirectangular projection (`[88]`, `snyder1987pp1395`)** | Local tangent plane ($x = R\Delta\lambda\cos\phi_0$, $y = R\Delta\phi$) | Relative error `< 0.03%` vs. Haversine up to ~14 km (`scripts/check_geometry.py`) | One `cos` (precomputed on regulator's latitude) + 2 subtractions + 1 multiplication | Used by `Vectorize` (Algorithms 1–4, pp. 34–35) to build heading vector $\vec{D}$ and target vector $\vec{C}$ |
| **Coordinate-difference box** | Axis-aligned degree box ($\Delta\phi \le \text{LatVic}$, $\Delta\lambda \le \text{LongVic}$) | Coarse rectangular region ($0.001^\circ \approx 111\text{ m}$ in latitude, `usna-equivalents`; narrower in longitude by $\cos\phi$) | 2 subtractions + 2 comparisons (or 4 masked ops in Arithmetic GMW) | Used in PD-MPC (Algorithm 2, p. 35): **6 gates / 0.239 KB** in MOTION (`753×` less traffic than Haversine) |

## 3. Role in Privadome

In **Algorithm 1** (*DetectFieldOfView*, `pillai2024privadome`, p. 34), the conceptual non-MPC geometry starts by computing the physical distance `Dist` between each drone's GPS coordinate $(\Gamma_d^i, \lambda_d^i)$ and the citizen's coordinate $(\Gamma_c, \lambda_c)$ so that drones outside the citizen's `VicinityRadius` are discarded before angle testing.
On **p. 35 (§3.2, "Replacing Haversine distance with coordinate differences")**, the authors explain why `Dist` cannot simply be translated into MPC using Haversine's formula `[87]`:

1. **Non-linear functions are prohibitively expensive in MPC.** Haversine requires evaluating $\sin$, $\cos$, $\sqrt{\cdot}$, and $\arcsin$ on secret-shared values. Inside Arithmetic GMW (MOTION `[20]`), evaluating those transcendental functions requires polynomial approximations or heavy Boolean/garbled conversions.
2. **Concrete MOTION cost.** Privadome benchmarks computing a **single** pair's Haversine distance in MOTION at **`284` gates and `179.9 KB`** of communication (p. 35). Multiplied across $n = 1{,}000$ city-wide drones on every query, Haversine alone would consume roughly **`180 MB`** per query—destroying mobile feasibility before the angle-of-view math even starts.
3. **Privadome's two-part geometric simplification.**
   - *Vicinity filtering* replaces the circular Haversine radius with independent latitude and longitude difference thresholds (`LatVicinity`, `LongVicinity`), citing the USNA metric conversion table (`[55]`, `usna-equivalents`: $0.001^\circ \text{ latitude} \approx 111\text{ m}$). In MOTION, this drops the vicinity test to **`6` gates and `0.239 KB`** per drone (p. 35)—a **`753×` communication reduction** (recomputed in [`scripts/check_numbers.py`](../../scripts/check_numbers.py)).
   - *Angle computation* uses `Vectorize` (equirectangular projection, `snyder1987pp1395`), where $\cos(\Gamma_d^i \cdot \pi/180)$ depends **only on the drone's latitude** and can therefore be precomputed in the clear by the regulatory authority before entering MPC, avoiding any secret trigonometric gate!

Our verification script [`scripts/check_geometry.py`](../../scripts/check_geometry.py) confirms that at city scales up to roughly `14 km` (`0.1°` offset from Rome), the equirectangular Euclidean distance agrees with Haversine to better than **`0.03%`** (worst relative error $< 3 \times 10^{-4}$), and that leaving coordinate differences in degrees inside `Vectorize` (erratum A4) leaves the angle $\phi$ unchanged because $X$ and $Y$ share the same $\pi/180$ scale factor.

## 4. Limitations, nuances, and exam takeaways

- **Rectangular vs. circular vicinity (and latitude shrinkage).** Replacing Haversine's circle of radius $r$ with a coordinate box $(|\Delta\phi| \le \text{LatVic}, |\Delta\lambda| \le \text{LongVic})$ introduces two geometric distortions: (1) corners of a metric square are $\sqrt{2} \approx 1.41\times$ farther than the edge midpoint, and (2) while $0.001^\circ$ of latitude is always $\approx 111\text{ m}$, $0.001^\circ$ of longitude shrinks by $\cos\phi$ (for example, shrinking to half its equatorial width at latitude $60^\circ$, since $\cos 60^\circ = 1/2$). Citizens must scale `LongVicinity` by $1/\cos\phi_c$ if they want a metric square rather than a degree square.
- **Missing absolute value in Algorithms 2 and 4 (erratum A2 & artifact R3).** Replacing Haversine's always-non-negative distance with raw coordinate differences creates a subtle trap: `|LatDiff|` requires a comparison/absolute-value circuit, which Privadome omits to stay in Arithmetic GMW. With signed differences `(drone - citizen) - LatVic <= 0` (as implemented in `privadome2022code`), every drone south-west of the citizen satisfies `<= 0` regardless of how many kilometers away it is (`analysis/paper-errata.md` A2; `analysis/artifact-review.md` R3; verified by `scripts/check_geometry.py`). Squaring the differences (`(LatDiff)^2 - LatVic^2 <= 0`) would fix the one-sidedness in Arithmetic GMW at the cost of one extra multiplication and tighter 32-bit overflow headroom (own analysis).
- **Spherical vs. ellipsoidal error does not matter here.** Because consumer GPS accuracy on smartphones and drones is several meters (Privadome's Samsung M31 field trial had 1 error in 20 runs due to GPS drift, p. 37), Haversine's `~0.5%` spherical approximation error and equirectangular projection's `< 0.03%` local error are negligible compared to GPS noise—making Vincenty (`[94]`) completely unnecessary even outside MPC.
- **Q&A takeaway.** If asked *why Privadome drops Haversine's formula*, answer cleanly: Haversine is numerically superior to the spherical law of cosines for short distances, but its $\sin$, $\cos$, $\sqrt{\cdot}$, and $\arcsin$ operations require **284 gates and 179.9 KB per drone** in MOTION; replacing it with coordinate differences drops the cost to **6 gates and 0.239 KB**, while equirectangular `Vectorize` lets the regulator precompute $\cos(\text{lat})$ in the clear with `< 0.03%` geometric error at city scale.

## 5. References

`sinnott1984haversine`, `vincenty1975geodesics`, `snyder1987pp1395`, `usna-equivalents`, `gmw1987`, `pillai2024privadome`, `privadome2022code`.
