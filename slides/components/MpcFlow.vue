<script setup lang="ts">
/*
 * PD-MPC (paper §3, pp. 34-36; Algorithm 2, p. 35).
 * step 0: private inputs; 1: secret shares into the two-party computation;
 * 2: the same work for all n drones (oblivious, pp. 34-35);
 * 3: per-drone values to the phone, angle test on the phone ("early termination",
 *    21.5 MB -> 45.1 KB per loop iteration, p. 36).
 */
withDefaults(defineProps<{ step?: number }>(), { step: 0 })
</script>

<template>
  <svg viewBox="0 0 880 400" class="deck-mpc" role="img" aria-label="PD-MPC between the citizen and the regulatory authority">
    <defs>
      <marker id="pdM-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0,0 L10,5 L0,10 z" fill="#000000" />
      </marker>
      <marker id="pdM-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0,0 L10,5 L0,10 z" fill="#822433" />
      </marker>
    </defs>

    <!-- Parties and their private inputs -->
    <rect class="party" x="10" y="40" width="230" height="200" />
    <text class="h" x="125" y="72">Citizen's phone</text>
    <text class="t" x="125" y="120">my location</text>
    <text class="t" x="125" y="152">vicinity size</text>

    <rect class="party" x="640" y="40" width="230" height="200" />
    <text class="h" x="755" y="72">Regulator</text>
    <text class="t" x="755" y="120">n drones:</text>
    <text class="t" x="755" y="152">ID, position,</text>
    <text class="t" x="755" y="184">heading</text>

    <!-- Two-party computation -->
    <g v-if="step >= 1">
      <rect class="mpc" x="300" y="40" width="280" height="200" rx="14" />
      <text class="h blue" x="440" y="72">2PC (MOTION)</text>
      <line class="flow" x1="240" y1="136" x2="298" y2="136" />
      <line class="flow" x1="640" y1="136" x2="582" y2="136" />
      <text class="s" x="270" y="126">shares</text>
      <text class="s" x="610" y="126">shares</text>
    </g>

    <g v-if="step >= 2">
      <rect class="row" x="336" y="104" width="208" height="30" />
      <rect class="row" x="336" y="140" width="208" height="30" />
      <rect class="row" x="336" y="176" width="208" height="30" />
      <text class="s" x="440" y="125">drone 1</text>
      <text class="s" x="440" y="161">drone 2</text>
      <text class="s" x="440" y="197">… drone n</text>
      <text class="t blue" x="440" y="275">same work for every drone</text>
    </g>

    <!-- Output to the citizen, angle test on the phone -->
    <g v-if="step >= 3">
      <polyline class="flow out" points="300,215 270,215 270,330 242,330" />
      <rect class="party blue-box" x="10" y="290" width="230" height="80" />
      <text class="t blue" x="125" y="322">φ ≤ θ ? on phone</text>
      <text class="t blue" x="125" y="352">→ shortlist</text>
      <text class="t" x="560" y="332">per drone: 21.5 MB → 45 KB</text>
    </g>
  </svg>
</template>

<style scoped>
.deck-mpc {
  width: 100%;
  height: auto;
}
.party {
  fill: #ffffff;
  stroke: #000000;
  stroke-width: 2.5;
}
.blue-box {
  stroke: #822433;
  stroke-width: 3;
}
.mpc {
  fill: #ffffff;
  stroke: #822433;
  stroke-width: 3;
}
.row {
  fill: #ffffff;
  stroke: #822433;
  stroke-width: 2;
}
.h {
  font-size: 22px;
  font-weight: 600;
  text-anchor: middle;
  fill: #000000;
}
.t {
  font-size: 20px;
  text-anchor: middle;
  fill: #000000;
}
.s {
  font-size: 18px;
  text-anchor: middle;
  fill: #000000;
}
.blue {
  fill: #822433;
  font-weight: 600;
}
.flow {
  stroke: #000000;
  stroke-width: 2.5;
  fill: none;
  marker-end: url(#pdM-k);
}
.flow.out {
  stroke: #822433;
  stroke-width: 3;
  marker-end: url(#pdM-r);
}
</style>
