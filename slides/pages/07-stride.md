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

<Cite>STRIDE per element: lesson 11, slides 9–10; lesson 12, slide 9. Privadome: pp. 32, 38–39, 47–48. Full table: analysis/stride.md.</Cite>

<!--
- T, I, E: on the DFD
- S, R, D: appear with the audit trail
- T = TOCTOU (lesson 2), F1: future work (p. 47)
- I: factors F2, F3 (pp. 47–48)
- E: zero-days excluded (p. 39)
-->
