---
class: deck-table
table: true
section: Threats
---

# LINDDUN: seven threats tackled, one new leak

| | Threat | Where | With Privadome |
|---|---|---|---|
| <span class="deck-badge partly">L</span> | queries linked into a trace | query | partly: Tor assumed |
| <span class="deck-badge partly">I</span> | faces identify people | image | partly: box blur |
| <span class="deck-badge addressed">D</span> | nearby drones counted | query | addressed: same work for all drones |
| <span class="deck-badge partly">DD</span> | raw video kept | raw video | partly: well-intentioned drones only |
| <span class="deck-badge addressed">DD</span> | citizen's location disclosed | query | addressed: PD-MPC |
| <span class="deck-badge not">DD</span> | drone positions revealed | query result | not addressed: new leak |
| <span class="deck-badge addressed">U</span> | filmed without knowing | bystander | addressed: shortlist, audit |
| <span class="deck-badge partly">NC</span> | operator breaks promises | company | partly: signed audit trail |

<Cite>Privadome: pp. 31–32, 34–35, 38–39, 48. New leak: own analysis of Algorithm 2 (p. 35). Full table, with N: analysis/linddun.md.<br>Categories: <em>Threat Modeling and Secure Design</em>, slide 16.</Cite>

<!--
- same letters as on the DFD
- three addressed: D, location, U → core of Privadome
- L: Tor named, never evaluated (p. 39)
- I: blur gives no formal guarantee (Yang 2022)
- NC: rogue drones out of scope (p. 33)
- gold row: caused by Privadome itself, slide 14
-->
