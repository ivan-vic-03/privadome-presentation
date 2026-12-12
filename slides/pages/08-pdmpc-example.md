---
clicks: 4
section: Solution
---

# A citizen is flagged only if near and inside the cone

<FovExample :step="$clicks" />

<Cite>Algorithms 1 (p. 34) and 2 (p. 35), abridged; a circle is filled where the citizen's test ends. Illustrative camera d = 6 mm, f = 4 mm: θ = arctan(d/2f) = 36.9° (p. 33). 0.001° ≈ 111 m (p. 35).
Values from scripts/check_geometry.py.</Cite>

<!--
- drone heading north, D from two fixes
- θ: half angle of view
- click: three citizens A, B, C
- click: lines 1–2, radius 111 m → C stops
- click: lines 3–6, φ = angle between D and C
- A 18° → True; B 180° → False
- skipping lines leaks how many drones are near (p. 35)
- click: Algorithm 2, MPC lines run for every drone
- only the phone stops early: M13–M15
- radius → degrees: cheaper in MPC (p. 35)
-->
