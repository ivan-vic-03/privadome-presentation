# Privadome shields the querying citizen, with three gaps

<div class="pd-three" style="margin-top: 60px">
  <div v-click><div class="pd-key pd-orange">Leakage</div><div class="pd-sub">drone positions exposed</div></div>
  <div v-click><div class="pd-key">Trust</div><div class="pd-sub">regulator, drones trusted</div></div>
  <div v-click><div class="pd-key">Untested</div><div class="pd-sub">Tor, blur, TOCTOU</div></div>
</div>

<Cite>Leakage: own analysis of Algorithm 2 (p. 35), scripts/check_leakage.py. Trust model: pp. 32–33. Tor: p. 39. F1–F3: pp. 47–48.</Cite>

<!--
- leakage: DotP, NormSquare unmasked, every drone
- 3 fake-location queries → all positions, headings (own script)
- drones → delivery customers (Ding et al. 2022)
- click: regulator honest-but-curious, semi-honest MPC
- rogue drones, GoPro out of scope (p. 33)
- click: Tor named, not evaluated
- blur: no formal guarantee (Yang 2022)
- TOCTOU, SROS bypass, covert bit (F1–F3)
- published code: outputs to both parties (R5)
-->
