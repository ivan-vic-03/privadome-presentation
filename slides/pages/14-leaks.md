---
class: deck-table deck-roomy
clicks: 1
table: true
section: 'Results & Limits'
---

# Both designs leak: drone positions, or a drone count

| 1000 drones | Secret sharing (chosen) | Garbled circuits (rejected) |
|---|---|---|
| Citizen learns | <span class="deck-gap">unmasked values, every drone</span> | values of nearby drones |
| Regulator learns | nothing (Algorithm 2) | <span class="deck-gap">how many drones are near</span> |
| Data per query | 6.6 MB | 12.1 MB; without the leak, 685 MB |

<p v-click class="deck-line">Own analysis: <strong>3 queries</strong> from fake positions reveal where every drone is.</p>

<Cite>Algorithms 2 (p. 35) and 3 (p. 44). Data: Fig. 3 (p. 36); Fig. 8 with 10 drones nearby (p. 45); oblivious if (p. 44).<br>Own analysis: scripts/check_leakage.py, analysis/hypotheses.md H1.</Cite>

<!--
- DotP, NormSquare: not masked, sent for every drone
- click: 3 fake locations → all positions, headings
- queries anonymous → nobody notices
- garbled circuits: plain if runs only nearby drones
- regulator sees the traffic, counts them (p. 45)
- Algorithm 4: masked X, Y to both (p. 46)
- oblivious if hides it, 685 MB (p. 44)
-->
