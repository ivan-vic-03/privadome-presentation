<script setup lang="ts">
/*
 * PD-ROS (paper §4, pp. 37-39; Figure 5).
 * step 0: today, apps read the raw camera topic VideoFeed;
 * 1: Sanitizer-FE alone subscribes to VideoFeed, sends frames by a secure monitor call
 *    to the trusted blur, publishes PrivVideoFeed (p. 38);
 * 2: the launcher stores each app's manifest, the logger attests the normal world at each launch (p. 38);
 * 3: on a citizen's query the secure world signs and sends the audit trail (p. 38).
 */
withDefaults(defineProps<{ step?: number }>(), { step: 0 })

function cyl(x: number, y: number, w: number, h: number): string {
  const rx = w / 2
  const ry = 9
  return `M${x},${y + ry} a${rx},${ry} 0 0,0 ${w},0 a${rx},${ry} 0 0,0 ${-w},0 `
    + `v${h - 2 * ry} a${rx},${ry} 0 0,0 ${w},0 v${-(h - 2 * ry)}`
}
</script>

<template>
  <svg viewBox="0 0 880 400" class="deck-ros" role="img" aria-label="PD-ROS flow redirection and audit trail">
    <defs>
      <marker id="pdR-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#000000" />
      </marker>
      <marker id="pdR-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#822433" />
      </marker>
    </defs>

    <!-- Worlds -->
    <rect class="bound" x="10" y="30" width="510" height="360" />
    <text class="blabel" x="22" y="52">Normal world (operator)</text>
    <rect class="bound" :class="{ blueb: step >= 1 }" x="560" y="30" width="310" height="270" />
    <text class="blabel" x="572" y="52">Secure world (TrustZone)</text>

    <!-- Normal-world processes -->
    <rect class="el" x="30" y="75" width="150" height="56" rx="18" />
    <text class="lbl" x="105" y="103">Camera</text>
    <rect class="el" x="300" y="250" width="190" height="56" rx="18" />
    <text class="lbl" x="395" y="278">Apps</text>

    <!-- Today: raw feed straight to the apps -->
    <g v-if="step === 0" class="raw">
      <polyline class="hazard" points="180,103 240,103 240,278 298,278" />
      <polyline class="flow" points="180,103 240,103 240,278 298,278" />
      <text class="flbl" x="250" y="190">VideoFeed (raw)</text>
    </g>

    <!-- Redirection through the trusted sanitizer -->
    <g v-if="step >= 1" class="add">
      <rect class="el" x="300" y="75" width="190" height="56" rx="18" />
      <text class="lbl" x="395" y="103">Sanitizer-FE</text>
      <rect class="el" x="600" y="75" width="230" height="56" rx="18" />
      <text class="lbl" x="715" y="103">Trusted blur</text>
      <line class="flow k" x1="180" y1="103" x2="298" y2="103" />
      <text class="flbl k" x="239" y="93" text-anchor="middle">VideoFeed</text>
      <line class="flow" x1="490" y1="95" x2="598" y2="95" />
      <line class="flow" x1="600" y1="115" x2="492" y2="115" />
      <text class="flbl" x="545" y="150" text-anchor="middle">SMC</text>
      <line class="flow" x1="395" y1="131" x2="395" y2="248" />
      <text class="flbl" x="385" y="195" text-anchor="end">PrivVideoFeed</text>
    </g>

    <!-- Manifests and attestation into the audit trail -->
    <g v-if="step >= 2" class="add">
      <rect class="el" x="30" y="250" width="150" height="56" rx="18" />
      <text class="lbl" x="105" y="278">Launcher</text>
      <rect class="el" x="600" y="150" width="230" height="56" rx="18" />
      <text class="lbl" x="715" y="178">Audit logger</text>
      <path class="el" :d="cyl(630, 228, 170, 58)" />
      <text class="lbl" x="715" y="266">Audit trail</text>
      <polyline class="flow" points="105,306 105,345 540,345 540,190 598,190" />
      <text class="flbl" x="320" y="337" text-anchor="middle">manifests, attestation</text>
      <line class="flow" x1="715" y1="206" x2="715" y2="226" />
    </g>

    <!-- Citizen obtains the signed trail -->
    <g v-if="step >= 3" class="add">
      <rect class="el ext" x="610" y="335" width="210" height="50" />
      <text class="lbl" x="715" y="360">Citizen</text>
      <line class="flow both" x1="715" y1="290" x2="715" y2="333" />
      <text class="flbl" x="727" y="318">signed</text>
    </g>
  </svg>
</template>

<style scoped>
.deck-ros {
  width: 100%;
  height: auto;
}
.el {
  fill: #ffffff;
  stroke: #000000;
  stroke-width: 2.5;
}
.lbl {
  font-size: 20px;
  fill: #000000;
  text-anchor: middle;
  dominant-baseline: central;
}
.flow {
  fill: none;
  stroke: #000000;
  stroke-width: 2.5;
  marker-end: url(#pdR-k);
}
.flbl {
  font-size: 18px;
  fill: #000000;
}
.bound {
  fill: none;
  stroke: #000000;
  stroke-width: 2;
  stroke-dasharray: 8 6;
}
.bound.blueb {
  stroke: #822433;
  stroke-width: 3;
}
.blabel {
  font-size: 18px;
  font-style: italic;
  fill: #000000;
}
/* Threat: black dashes on a gold band; label in black on a gold halo. */
.raw .hazard {
  fill: none;
  stroke: #d7a900;
  stroke-width: 10;
}
.raw .flow {
  stroke-dasharray: 10 6;
}
.raw .flbl {
  font-weight: 600;
  paint-order: stroke;
  stroke: #d7a900;
  stroke-width: 10px;
  stroke-linejoin: round;
}
.add .el {
  stroke: #822433;
  stroke-width: 3;
}
.add .lbl {
  fill: #822433;
  font-weight: 600;
}
.add .flow {
  stroke: #822433;
  stroke-width: 3;
  marker-end: url(#pdR-r);
}
.add .flow.both {
  marker-start: url(#pdR-r);
}
.add .flbl {
  fill: #822433;
  font-weight: 600;
}
.add .flow.k {
  stroke: #000000;
  stroke-width: 2.5;
  marker-end: url(#pdR-k);
}
.add .flbl.k {
  fill: #000000;
  font-weight: 400;
}
</style>
