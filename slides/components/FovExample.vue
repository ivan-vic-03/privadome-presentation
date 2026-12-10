<script setup lang="ts">
/*
 * Worked example of Algorithms 1 and 2 (paper pp. 33-35), top view, 1 px = 1 m.
 * Every number comes from scripts/check_geometry.py (illustrative camera d = 6 mm, f = 4 mm):
 *   theta = arctan(6 / 8) = 36.87 deg (half angle)
 *   drone (41.9000, 12.5000) heading north; vicinity 0.001 deg = 111.2 m N-S, 82.8 m E-W
 *   A in view     C = (33.1, 100.1) m  phi = 18.30 deg  near, shortlisted
 *   B behind      C = (0.0, -89.0) m   phi = 180 deg    near, not shortlisted
 *   C to the side C = (248.3, 22.2) m  phi = 84.88 deg  not near
 * step: pass $clicks (0 cone, 1 citizens, 2 vicinity test, 3 angle test).
 * Red: flagged (shortlisted). Warm grey: ruled out.
 */
withDefaults(defineProps<{ step?: number }>(), { step: 0 })

const O = { x: 300, y: 248 } // drone
const A = { x: O.x + 33.1, y: O.y - 100.1 }
const B = { x: O.x + 0.0, y: O.y + 89.0 }
const C = { x: O.x + 248.3, y: O.y - 22.2 }
const L = 190 // cone length drawn
const sinT = 0.6
const cosT = 0.8 // sin and cos of 36.87 deg
const sinPhi = 33.1 / Math.hypot(33.1, 100.1)
const cosPhi = 100.1 / Math.hypot(33.1, 100.1)
const vic = { x: O.x - 82.8, y: O.y - 111.2, w: 165.6, h: 222.4 }
</script>

<template>
  <svg viewBox="0 0 880 400" class="deck-fov" role="img" aria-label="Field-of-view test on three citizens">
    <defs>
      <marker id="pdF-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0,0 L10,5 L0,10 z" fill="#000000" />
      </marker>
    </defs>

    <!-- Camera cone and heading vector D -->
    <path class="cone" :d="`M${O.x},${O.y} L${O.x - L * sinT},${O.y - L * cosT} L${O.x + L * sinT},${O.y - L * cosT} Z`" />
    <line class="edge" :x1="O.x" :y1="O.y" :x2="O.x - L * sinT" :y2="O.y - L * cosT" />
    <line class="edge" :x1="O.x" :y1="O.y" :x2="O.x + L * sinT" :y2="O.y - L * cosT" />
    <line class="heading" :x1="O.x" :y1="O.y" :x2="O.x" :y2="O.y - 72" />
    <text class="t vec" :x="O.x - 10" :y="O.y - 44" text-anchor="end">D</text>

    <!-- Half-angle theta arc on the uncluttered left side of the cone -->
    <path class="arc" :d="`M${O.x - 74 * sinT},${O.y - 74 * cosT} A74,74 0 0,1 ${O.x},${O.y - 74}`" />
    <text class="t" :x="O.x - 28" :y="O.y - 84" text-anchor="middle">θ</text>

    <!-- Scale bar -->
    <line class="scale" x1="20" y1="382" x2="120" y2="382" />
    <text class="t" x="20" y="368">100 m</text>

    <!-- Parameters and rules -->
    <g class="rules">
      <text class="t" x="620" y="284">camera: θ = 36.9°</text>
      <text :class="['t', { on: step === 2 }]" x="620" y="322">1. near: |Δ| ≤ 0.001°</text>
      <text :class="['t', { on: step >= 3 }]" x="620" y="360">2. in view: φ ≤ θ</text>
    </g>

    <!-- Test 1: vicinity box (drawn before dots and labels) -->
    <g v-if="step >= 2">
      <rect class="vic" :x="vic.x" :y="vic.y" :width="vic.w" :height="vic.h" />
      <text class="t no-text" :x="C.x" :y="C.y + 42" text-anchor="middle">C: too far</text>
    </g>

    <!-- Test 2: rays and phi angle (drawn BEFORE citizen dots so dots sit cleanly on top) -->
    <g v-if="step >= 3">
      <line class="ray yes-line" :x1="O.x" :y1="O.y" :x2="A.x" :y2="A.y" />
      <path class="arc yes-arc" :d="`M${O.x},${O.y - 60} A60,60 0 0,1 ${O.x + 60 * sinPhi},${O.y - 60 * cosPhi}`" />
      <text class="t yes-text" :x="O.x + 14" :y="O.y - 68" text-anchor="middle">φ</text>
      <text class="t yes-text" :x="O.x" y="72" text-anchor="middle">A: φ = 18°, in view</text>
      <line class="ray no-line" :x1="O.x" :y1="O.y" :x2="B.x" :y2="B.y" />
      <text class="t no-text" :x="O.x" y="390" text-anchor="middle">B: φ = 180°</text>
    </g>

    <!-- Drone marker -->
    <rect class="drone" :x="O.x - 9" :y="O.y - 9" width="18" height="18" />
    <text class="t" :x="O.x + 16" :y="O.y + 24">drone</text>

    <!-- Citizens (painted on top of rays) -->
    <g v-if="step >= 1">
      <circle :class="['person', { yes: step >= 3 }]" :cx="A.x" :cy="A.y" r="10" />
      <text class="t" :x="A.x + 16" :y="A.y + 7">A</text>
      <circle :class="['person', { no: step >= 3 }]" :cx="B.x" :cy="B.y" r="10" />
      <text class="t" :x="B.x + 16" :y="B.y + 7">B</text>
      <circle :class="['person', { no: step >= 2 }]" :cx="C.x" :cy="C.y" r="10" />
      <text class="t" :x="C.x + 16" :y="C.y + 7">C</text>
    </g>
  </svg>
</template>

<style scoped>
.deck-fov {
  width: 100%;
  height: auto;
}
.t {
  font-size: 20.5px;
  fill: #000000;
}
.vec {
  font-weight: 600;
}
.cone {
  fill: #d7d3c7;
  stroke: none;
}
.edge {
  stroke: #000000;
  stroke-width: 2;
}
.heading {
  stroke: #000000;
  stroke-width: 3;
  marker-end: url(#pdF-k);
}
.arc {
  fill: none;
  stroke: #000000;
  stroke-width: 2;
}
.yes-arc {
  stroke: #822433;
  stroke-width: 2.5;
}
.drone {
  fill: #000000;
}
.scale {
  stroke: #000000;
  stroke-width: 4;
}
.vic {
  fill: none;
  stroke: #000000;
  stroke-width: 2.5;
  stroke-dasharray: 8 6;
}
.person {
  fill: #ffffff;
  stroke: #000000;
  stroke-width: 3;
}
.person.yes {
  fill: #822433;
  stroke: #822433;
}
.person.no {
  fill: #aaa38e;
  stroke: #000000;
}
.ray {
  stroke-width: 2.5;
  stroke-dasharray: 6 5;
}
.yes-line {
  stroke: #822433;
}
.no-line {
  stroke: #000000;
}
.yes-text {
  fill: #822433;
  font-weight: 600;
}
.no-text {
  fill: #000000;
  font-weight: 600;
}
.rules .t {
  fill: #000000;
}
.rules .t.on {
  fill: #000000;
  font-weight: 600;
}
</style>
