<script setup lang="ts">
/*
 * Specific problem, limitations of prior work, and threat-model scope (slide 6).
 * Covers assignment item 5: attacker/risk, assumptions, why existing approaches fail.
 * step 0: the two questions; 1: why existing approaches fall short; 2: assumptions and scope.
 */
withDefaults(defineProps<{ step?: number }>(), { step: 0 })
</script>

<template>
  <svg viewBox="0 0 880 390" class="deck-prob" role="img" aria-label="Privadome problem statement, prior work gaps, and threat-model assumptions">
    <!-- Core two questions -->
    <g>
      <text class="q" x="0" y="42">1. Which drones filmed me, <tspan class="accent">privately</tspan>?</text>
      <text class="q" x="0" y="96">2. Was footage sanitized, <tspan class="accent">provably</tspan>?</text>
    </g>

    <!-- Why existing approaches are not enough -->
    <g v-if="step >= 1">
      <rect class="card" x="0" y="144" width="424" height="228" />
      <rect class="head-grey" x="0" y="144" width="424" height="44" />
      <text class="ch" x="18" y="173">Why existing work is not enough</text>
      <text class="item" x="18" y="224">• FPV detectors: no autonomous drones</text>
      <text class="item" x="18" y="274">• Privaros, AliDrone: airspaces, not people</text>
      <text class="item" x="18" y="324">• Plain queries: history de-identifies</text>
    </g>

    <!-- Threat-model assumptions and scope -->
    <g v-if="step >= 2">
      <rect class="card" x="452" y="144" width="428" height="228" />
      <rect class="head-gold" x="452" y="144" width="428" height="44" />
      <text class="ch" x="470" y="173">Assumptions and scope</text>
      <text class="item" x="470" y="224">• Regulator: honest-but-curious, live GPS</text>
      <text class="item" x="470" y="274">• DSPs untrusted; drone TEE attested</text>
      <text class="item" x="470" y="324">• Excluded: rogue drones, GoPros, audio</text>
    </g>
  </svg>
</template>

<style scoped>
.deck-prob {
  width: 100%;
  height: auto;
  overflow: visible;
}
.q {
  font-size: 30px;
  fill: #000000;
}
.accent {
  fill: #822433;
  font-weight: 600;
}
.card {
  fill: #ffffff;
  stroke: #000000;
  stroke-width: 2;
}
.head-grey {
  fill: #d7d3c7;
  stroke: #000000;
  stroke-width: 2;
}
.head-gold {
  fill: #d7a900;
  stroke: #000000;
  stroke-width: 2;
}
.ch {
  font-size: 21px;
  font-weight: 600;
  fill: #000000;
}
.item {
  font-size: 20.5px;
  fill: #000000;
}
</style>
