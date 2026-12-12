<script setup lang="ts">
/*
 * Three reasons for choosing Privadome (slide 2), keywords only.
 * The details are in the presenter notes; scripts/lint_slides.py counts these words.
 * step 0: MPC + TEE; 1: Law; 2: Bystanders.
 */
withDefaults(defineProps<{ step?: number }>(), { step: 0 })
</script>

<template>
  <svg viewBox="0 0 880 390" class="deck-why" role="img" aria-label="Three reasons for choosing Privadome: MPC and TEE, Law, Bystanders">
    <!-- Pillar 1: MPC + TEE -->
    <g>
      <rect class="card" x="0" y="84" width="276" height="200" />
      <rect class="head" x="0" y="84" width="276" height="88" />
      <text class="ch" x="138" y="128">MPC + TEE</text>
      <text class="sub" x="138" y="195">multi-party</text>
      <text class="sub" x="138" y="228">computation,</text>
      <text class="sub" x="138" y="261">trusted hardware</text>
    </g>

    <!-- Pillar 2: Law -->
    <g v-if="step >= 1">
      <rect class="card" x="302" y="84" width="276" height="200" />
      <rect class="head" x="302" y="84" width="276" height="88" />
      <text class="ch" x="440" y="128">Law</text>
      <text class="sub" x="440" y="228">provable compliance</text>
    </g>

    <!-- Pillar 3: Bystanders -->
    <g v-if="step >= 2">
      <rect class="card" x="604" y="84" width="276" height="200" />
      <rect class="head" x="604" y="84" width="276" height="88" />
      <text class="ch" x="742" y="128">Bystanders</text>
      <text class="sub" x="742" y="228">never asked</text>
    </g>
  </svg>
</template>

<style scoped>
.deck-why {
  width: 100%;
  height: auto;
  overflow: visible;
}
.card {
  fill: #ffffff;
  stroke: #000000;
  stroke-width: 2;
}
.head {
  fill: #822433;
  stroke: #822433;
  stroke-width: 2;
}
.ch {
  font-size: 32px;
  font-weight: 600;
  fill: #ffffff;
  text-anchor: middle;
  dominant-baseline: central;
}
.sub {
  font-size: 25px;
  fill: #000000;
  text-anchor: middle;
  dominant-baseline: central;
}
</style>
