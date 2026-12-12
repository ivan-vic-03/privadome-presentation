---
clicks: 3
section: Solution
---

# The regulator runs the test without seeing the location

<MpcFlow :step="$clicks" />

<Cite>Algorithm 2 (p. 35); §3.2–3.3 (pp. 34–36). Arithmetic secret sharing in MOTION (Braun et al. 2022).<br>Course: <em>Privacy-Preserving Computation</em>, slides 87–90 and 147.</Cite>

<!--
- inputs stay private
- click: secret shares, two parties
- click: all n drones, same work
- no count of nearby drones (GC leaks it, p. 44)
- click: early termination on phone (arccos, sqrt, div)
- 1-drone 21.5 MB → 45.1 KB; batched 6.6 KB/drone
- arithmetic only avoids Boolean switch: 104.7 → 6.59 MB
- price: per-drone values reach citizen
-->
