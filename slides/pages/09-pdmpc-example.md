---
clicks: 3
section: Solution
---

# A citizen is flagged only if near and inside the cone

<FovExample :step="$clicks" />

<Cite>Algorithms 1 (p. 34) and 2 (p. 35), abridged; filled circle: the test ends there. 0.001° ≈ 111 m (p. 35).<br>θ = arctan(d/2f): d sensor dimension, f lens focal length (p. 33). Illustrative d = 6 mm, f = 4 mm: θ = 36.9°.</Cite>

<!--
- drone heading north, D from two fixes
- θ: half angle of view
- three citizens A, B, C
- click: lines 1–2, radius 111 m → C stops
- click: lines 3–6, φ = angle between D and C
- A 18° → True; B 180° → False
- skipping lines leaks how many drones are near (p. 35)
- click: Algorithm 2, MPC lines run for every drone
- only the phone stops early: M13–M15
- radius → degrees: cheaper in MPC (p. 35)
-->
