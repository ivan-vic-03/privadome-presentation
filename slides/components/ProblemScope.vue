<script setup lang="ts">
/*
 * The specific problem (slide 8), keywords only: assignment item 5 asks for the
 * privacy risk, why existing approaches are not enough, and the assumptions.
 * The details are in the presenter notes; scripts/lint_slides.py counts these words.
 * step 0: the two questions; 1: what existing work covers (gold: its gap, p. 41);
 * 2: trust assumptions (pp. 32-33).
 */
withDefaults(defineProps<{ step?: number }>(), { step: 0 })
</script>

<template>
  <svg viewBox="0 0 880 390" class="deck-prob" role="img" aria-label="Two questions a citizen cannot answer, the gap of existing work, and the trust assumptions">
    <!-- The two questions -->
    <g>
      <rect class="card" x="0" y="50" width="424" height="190" />
      <text class="q" x="212" y="104">Who filmed me?</text>
      <rect class="card" x="456" y="50" width="424" height="190" />
      <text class="q" x="668" y="104">Was footage sanitized?</text>
    </g>

    <!-- Why existing work is not enough: FPV detectors; Privaros and AliDrone -->
    <g v-if="step >= 1">
      <rect class="gap" x="112" y="158" width="200" height="50" />
      <text class="key" x="212" y="183">FPV-only</text>
      <rect class="gap" x="568" y="158" width="200" height="50" />
      <text class="key" x="668" y="183">airspace-only</text>
    </g>

    <!-- Trust assumptions -->
    <g v-if="step >= 2">
      <rect class="trust" x="0" y="280" width="880" height="62" />
      <text class="key" x="440" y="311">Assumed: TEE, semi-honest regulator</text>
    </g>
  </svg>
</template>

<style scoped>
.deck-prob {
  width: 100%;
  height: auto;
  overflow: visible;
}
.card {
  fill: #ffffff;
  stroke: #000000;
  stroke-width: 2;
}
.q {
  font-size: 32px;
  font-weight: 600;
  fill: #000000;
  text-anchor: middle;
  dominant-baseline: central;
}
.key {
  font-size: 25px;
  fill: #000000;
  text-anchor: middle;
  dominant-baseline: central;
}
.gap {
  fill: #d7a900;
  stroke: #000000;
  stroke-width: 1.5;
}
.trust {
  fill: #d7d3c7;
  stroke: #000000;
  stroke-width: 2;
}
</style>
