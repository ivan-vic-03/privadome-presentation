---
class: deck-table
table: true
section: Threats
---

# STRIDE: two threats inside the drone stay open

| | Threat | Where | With Privadome |
|---|---|---|---|
| <span class="deck-badge sq partly">S</span> | old or foreign audit trail | audit trail | partly: signed, no nonce |
| <span class="deck-badge sq partly">T</span> | changed after attestation | camera, apps | partly: attested at boot, launch |
| <span class="deck-badge sq addressed">R</span> | operator denies processing | audit trail | addressed: signed manifests |
| <span class="deck-badge sq not">I</span> | app bypasses SROS | apps | not addressed: sockets, covert bit |
| <span class="deck-badge sq addressed">D</span> | audit requests ignored | audit trail | addressed by policy: reported |
| <span class="deck-badge sq not">E</span> | zero-day in kernel or ROS | camera, apps | not addressed: assumed away |

<Cite>Privadome: pp. 32, 38–39, 47–48. SROS: Secure ROS. Full table: analysis/stride.md.<br>STRIDE per element: <em>Threat Modeling and Secure Design</em>, slides 9–10; <em>Drones</em>, slide 9.</Cite>

<!--
- T, I, E: on the DFD
- S, R, D: appear with the audit trail
- T = TOCTOU, seen in class, F1: future work (p. 47)
- I: factors F2, F3 (pp. 47–48)
- E: zero-days excluded (p. 39)
-->
