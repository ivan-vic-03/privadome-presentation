---
section: 'Results & Limits'
---

# Privadome shields the querying citizen, with three gaps

<div class="deck-three deck-gaps" style="margin-top: 60px">
  <div v-click><div class="deck-key"><span class="deck-gap">Leakage</span></div><div class="deck-sub">drone positions exposed</div></div>
  <div v-click><div class="deck-key">Trust</div><div class="deck-sub">semi-honest regulator, TEEs</div></div>
  <div v-click><div class="deck-key">Untested</div><div class="deck-sub">Tor, blur, TOCTOU</div></div>
</div>

<Cite>Leakage: own analysis of Algorithm 2 (p. 35), scripts/check_leakage.py. Trust model: pp. 32–33. Tor: p. 39. F1–F3: pp. 47–48.</Cite>

<!--
- click: DotP, NormSquare unmasked for every drone
- 3 fake-location queries → all positions, headings (own script)
- drones → delivery customers (Ding et al. 2022)
- click: regulator honest-but-curious, semi-honest MPC
- DSPs untrusted, TEE trusted; rogues, GoPros excluded
- click: Tor named, not evaluated
- blur: no formal guarantee (Yang 2022)
- TOCTOU, SROS bypass, covert bit (F1–F3)
- published code: outputs to both parties (R5)
-->
