<script setup lang="ts">
/*
 * PD-ROS (paper §4, pp. 37-39; Figure 5).
 * step 0: today, apps read the raw camera topic VideoFeed;
 * 1: Sanitizer-FE alone subscribes to VideoFeed, sends frames by a secure monitor call
 *    to the trusted blur, publishes PrivVideoFeed (p. 38);
 * 2: the launcher stores each app's SROS manifest, while the secure-world audit logger
 *    attests the normal world at each launch (p. 38);
 * 3: on a citizen's query the audit logger signs and sends the audit trail (p. 38, Figure 5).
 */
import { useId } from 'vue'

withDefaults(defineProps<{ step?: number }>(), { step: 0 })

// One marker id per instance: a shared id would resolve to a hidden slide and lose the arrowheads.
const uid = useId()
const arrows = { '--arrow-k': `url(#${uid}-k)`, '--arrow-r': `url(#${uid}-r)` }

function cyl(x: number, y: number, w: number, h: number): string {
  const rx = w / 2
  const ry = 8
  return `M${x},${y + ry} a${rx},${ry} 0 0,0 ${w},0 a${rx},${ry} 0 0,0 ${-w},0 `
    + `v${h - 2 * ry} a${rx},${ry} 0 0,0 ${w},0 v${-(h - 2 * ry)}`
}
</script>

<template>
  <svg viewBox="0 0 880 400" class="deck-ros" :style="arrows" role="img" aria-label="PD-ROS flow redirection and audit trail">
    <defs>
      <marker :id="`${uid}-k`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#000000" />
      </marker>
      <marker :id="`${uid}-r`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#822433" />
      </marker>
    </defs>

    <!-- Worlds -->
    <rect class="bound" x="10" y="28" width="478" height="362" />
    <text class="blabel" x="22" y="51">Normal world (operator)</text>
    <rect class="bound" :class="{ accentb: step >= 1 }" x="578" y="28" width="292" height="278" />
    <text class="blabel" x="590" y="51">Secure world (TrustZone)</text>

    <!-- Normal-world processes -->
    <rect class="el" x="26" y="76" width="136" height="54" rx="18" />
    <text class="lbl" x="94" y="103">Camera</text>
    <rect class="el" x="284" y="248" width="184" height="54" rx="18" />
    <text class="lbl" x="376" y="275">Apps</text>

    <!-- Today: raw feed straight to the apps -->
    <g v-if="step === 0" class="raw">
      <polyline class="hazard" points="162,103 224,103 224,275 282,275" />
      <polyline class="flow" points="162,103 224,103 224,275 282,275" />
      <rect class="pill" x="136" y="172" width="184" height="32" rx="4" />
      <text class="flbl pill-text" x="228" y="189">VideoFeed (raw)</text>
    </g>

    <!-- Redirection through the trusted sanitizer -->
    <g v-if="step >= 1" class="add">
      <rect class="el" x="284" y="76" width="184" height="54" rx="18" />
      <text class="lbl" x="376" y="103">Sanitizer-FE</text>
      <rect class="el" x="604" y="76" width="216" height="54" rx="18" />
      <text class="lbl" x="712" y="103">Trusted blur</text>
      <line class="flow k" x1="162" y1="103" x2="282" y2="103" />
      <text class="flbl k" x="222" y="92" text-anchor="middle">VideoFeed</text>
      <line class="flow" x1="468" y1="94" x2="602" y2="94" />
      <line class="flow" x1="604" y1="114" x2="470" y2="114" />
      <text class="flbl" x="533" y="82" text-anchor="middle">SMC</text>
      <line class="flow" x1="376" y1="130" x2="376" y2="246" />
      <text class="flbl" x="364" y="194" text-anchor="end">PrivVideoFeed</text>
    </g>

    <!-- Manifests from launcher; attestation performed by the secure-world audit logger -->
    <g v-if="step >= 2" class="add">
      <rect class="el" x="26" y="248" width="150" height="54" rx="18" />
      <text class="lbl" x="101" y="275">Launcher</text>
      <rect class="el" x="604" y="146" width="216" height="52" rx="18" />
      <text class="lbl" x="712" y="172">Audit logger</text>
      <path class="el" :d="cyl(626, 246, 172, 52)" />
      <text class="lbl" x="712" y="278">Audit trail</text>
      <line class="flow" x1="604" y1="163" x2="490" y2="163" />
      <text class="flbl" x="536" y="149" text-anchor="middle">attests</text>
      <polyline class="flow" points="101,302 101,346 533,346 533,186 602,186" />
      <text class="flbl" x="316" y="336" text-anchor="middle">SROS manifests</text>
      <line :class="['flow', { both: step >= 3 }]" x1="712" y1="200" x2="712" y2="244" />
    </g>

    <!-- The citizen asks the logger, which signs and sends the trail -->
    <g v-if="step >= 3" class="add">
      <rect class="el ext" x="606" y="342" width="212" height="48" />
      <text class="lbl" x="712" y="366">Citizen</text>
      <polyline class="flow both" points="822,172 848,172 848,366 820,366" />
      <text class="flbl" x="836" y="330" text-anchor="end">signed trail</text>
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
  font-size: 20.5px;
  fill: #000000;
  text-anchor: middle;
  dominant-baseline: central;
}
.flow {
  fill: none;
  stroke: #000000;
  stroke-width: 2.5;
  marker-end: var(--arrow-k);
}
.flbl {
  font-size: 20.5px;
  fill: #000000;
}
.bound {
  fill: none;
  stroke: #000000;
  stroke-width: 2;
  stroke-dasharray: 8 6;
}
.bound.accentb {
  stroke: #822433;
  stroke-width: 3;
}
.blabel {
  font-size: 20.5px;
  font-style: italic;
  fill: #000000;
}
/* Threat: black dashes on a gold band; label in a solid gold pill. */
.raw .hazard {
  fill: none;
  stroke: #d7a900;
  stroke-width: 10;
}
.raw .flow {
  stroke-dasharray: 10 6;
}
.raw .pill {
  fill: #d7a900;
  stroke: #000000;
  stroke-width: 1.5;
}
.raw .pill-text {
  font-weight: 600;
  text-anchor: middle;
  dominant-baseline: central;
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
  marker-end: var(--arrow-r);
}
.add .flow.both {
  marker-start: var(--arrow-r);
}
.add .flbl {
  fill: #822433;
  font-weight: 600;
}
.add .flow.k {
  stroke: #000000;
  stroke-width: 2.5;
  marker-end: var(--arrow-k);
}
.add .flbl.k {
  fill: #000000;
  font-weight: 400;
}
</style>
