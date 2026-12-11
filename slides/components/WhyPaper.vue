<script setup lang="ts">
/*
 * Three reasons for choosing Privadome (slide 2).
 * Connects the paper to course topics (lessons 2, 4, 11, 12) and bystander privacy.
 * step 0: MPC + TEE; 1: Law + PETs; 2: Bystanders.
 */
withDefaults(defineProps<{ step?: number }>(), { step: 0 })
</script>

<template>
  <svg viewBox="0 0 880 390" class="deck-why" role="img" aria-label="Three reasons for choosing Privadome: MPC and TEE, Law and PETs, Bystanders">
    <!-- Pillar 1: MPC + TEE -->
    <g>
      <rect class="card" x="0" y="24" width="276" height="328" />
      <rect class="head" x="0" y="24" width="276" height="56" />
      <text class="ch" x="138" y="53">MPC + TEE</text>
      <text class="sub" x="18" y="118">Two core course tools</text>
      <text class="sub" x="18" y="144">working together</text>
      <line class="sep" x1="18" y1="166" x2="258" y2="166" />
      <text class="item" x="18" y="206">• 2PC hides location</text>
      <text class="item" x="32" y="232">(lesson 4)</text>
      <text class="item" x="18" y="278">• TrustZone attests</text>
      <text class="item" x="32" y="304">blurring (lesson 2)</text>
    </g>

    <!-- Pillar 2: Law + PETs -->
    <g v-if="step >= 1">
      <rect class="card" x="302" y="24" width="276" height="328" />
      <rect class="head" x="302" y="24" width="276" height="56" />
      <text class="ch" x="440" y="53">Law + PETs</text>
      <text class="sub" x="320" y="118">Regulation meets</text>
      <text class="sub" x="320" y="144">technical proof</text>
      <line class="sep" x1="320" y1="166" x2="560" y2="166" />
      <text class="item" x="320" y="206">• Regulator already</text>
      <text class="item" x="334" y="232">tracks the fleet</text>
      <text class="item" x="320" y="278">• Audit trails turn</text>
      <text class="item" x="334" y="304">rules into evidence</text>
    </g>

    <!-- Pillar 3: Bystanders -->
    <g v-if="step >= 2">
      <rect class="card" x="604" y="24" width="276" height="328" />
      <rect class="head" x="604" y="24" width="276" height="56" />
      <text class="ch" x="742" y="53">Bystanders</text>
      <text class="sub" x="622" y="118">Filmed in public,</text>
      <text class="sub" x="622" y="144">never asked</text>
      <line class="sep" x1="622" y1="166" x2="862" y2="166" />
      <text class="item" x="622" y="206">• No account, no</text>
      <text class="item" x="636" y="232">consent (lesson 11)</text>
      <text class="item" x="622" y="278">• Real delivery-drone</text>
      <text class="item" x="636" y="304">privacy tension</text>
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
  font-size: 24px;
  font-weight: 600;
  fill: #ffffff;
  text-anchor: middle;
  dominant-baseline: central;
}
.sub {
  font-size: 20.5px;
  font-weight: 600;
  fill: #822433;
}
.sep {
  stroke: #d7d3c7;
  stroke-width: 2;
}
.item {
  font-size: 20px;
  fill: #000000;
}
</style>
