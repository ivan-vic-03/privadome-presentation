---
clicks: 3
section: Solution
---

# A citizen is flagged only if near and inside the cone

<FovExample :step="$clicks" />

<Cite>Algorithms 1–2 (pp. 33–35). Illustrative camera d = 6 mm, f = 4 mm: θ = arctan(d/2f) = 36.9° (p. 33). 0.001° ≈ 111 m (p. 35).
Values from scripts/check_geometry.py.</Cite>

<!--
- drone heading north, D from two fixes
- θ: half angle of view
- click: three citizens A, B, C
- click: test 1, |Δlat|, |Δlon| ≤ 0.001° → C out
- click: test 2, φ = angle(D, C)
- A 18° in, B 180° out
- only A shortlisted
- flat-earth approx: < 0.03% error to 14 km
-->
