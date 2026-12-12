<script setup lang="ts">
/*
 * PD-MPC (paper §3, pp. 34-36; Algorithm 2, p. 35).
 * step 0: private inputs; 1: secret shares into the two-party computation;
 * 2: the same work for all n drones (oblivious, pp. 34-35);
 * 3: per-drone values to the phone, which finishes the two tests in the clear (pp. 35-36):
 *    angle ("early termination"), 21.5 MB -> 45.1 KB for one loop iteration, i.e. one drone;
 *    nearness, 104.7 -> 6.59 MB per query at n = 1000, as MPC needs no Boolean switch.
 */
import { useId } from 'vue'

withDefaults(defineProps<{ step?: number }>(), { step: 0 })

// One marker id per instance: a shared id would resolve to a hidden slide and lose the arrowheads.
const uid = useId()
const arrows = { '--arrow-k': `url(#${uid}-k)`, '--arrow-r': `url(#${uid}-r)` }
</script>

<template>
  <svg viewBox="0 0 880 400" class="deck-mpc" :style="arrows" role="img" aria-label="PD-MPC between the citizen and the regulatory authority">
    <defs>
      <marker :id="`${uid}-k`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0,0 L10,5 L0,10 z" fill="#000000" />
      </marker>
      <marker :id="`${uid}-r`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0,0 L10,5 L0,10 z" fill="#822433" />
      </marker>
    </defs>

    <!-- Parties and their private inputs -->
    <rect class="party" x="10" y="36" width="216" height="196" />
    <text class="h" x="118" y="68">Citizen's phone</text>
    <text class="t" x="118" y="118">my location</text>
    <text class="t" x="118" y="152">vicinity size</text>

    <rect class="party" x="654" y="36" width="216" height="196" />
    <text class="h" x="762" y="68">Regulator</text>
    <text class="t" x="762" y="118">n drones:</text>
    <text class="t" x="762" y="152">ID, position,</text>
    <text class="t" x="762" y="186">heading</text>

    <!-- Two-party computation -->
    <g v-if="step >= 1">
      <rect class="mpc" x="312" y="36" width="256" height="196" rx="14" />
      <text class="h accent" x="440" y="68">Two-party MPC</text>
      <line class="flow" x1="226" y1="134" x2="310" y2="134" />
      <line class="flow" x1="654" y1="134" x2="570" y2="134" />
      <text class="s" x="269" y="122">shares</text>
      <text class="s" x="611" y="122">shares</text>
    </g>

    <g v-if="step >= 2">
      <rect class="row" x="342" y="96" width="196" height="32" />
      <rect class="row" x="342" y="136" width="196" height="32" />
      <rect class="row" x="342" y="176" width="196" height="32" />
      <text class="s" x="440" y="119">drone 1</text>
      <text class="s" x="440" y="159">drone 2</text>
      <text class="s" x="440" y="199">… drone n</text>
      <text class="t accent" x="440" y="266">same work for every drone</text>
    </g>

    <!-- Output to the citizen, angle test on the phone -->
    <g v-if="step >= 3">
      <polyline class="flow out" points="312,210 278,210 278,334 242,334" />
      <rect class="party accent-box" x="10" y="292" width="230" height="84" />
      <text class="t accent" x="125" y="326">near? φ ≤ θ?</text>
      <text class="t accent" x="125" y="358">→ shortlist</text>
      <text class="t opt strong" x="312" y="308">Tests finished on the phone cost less data:</text>
      <text class="t opt" x="312" y="342">φ: 21.5 MB → 45 KB per drone</text>
      <text class="t opt" x="312" y="374">near: 105 → 6.6 MB per query, 1000 drones</text>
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
.accent-box {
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
  font-size: 20.5px;
  text-anchor: middle;
  fill: #000000;
}
.opt {
  text-anchor: start;
}
.strong {
  font-weight: 600;
}
.s {
  font-size: 20.5px;
  text-anchor: middle;
  fill: #000000;
}
.accent {
  fill: #822433;
  font-weight: 600;
}
.flow {
  stroke: #000000;
  stroke-width: 2.5;
  fill: none;
  marker-end: var(--arrow-k);
}
.flow.out {
  stroke: #822433;
  stroke-width: 3;
  marker-end: var(--arrow-r);
}
</style>
