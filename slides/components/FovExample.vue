<script setup lang="ts">
/*
 * Worked example (slide 9) of Algorithms 1 and 2 (paper pp. 33-35): top view on the left, pseudocode on
 * the right, one box per algorithm, with the citizens that reach each line. Circled letter = citizen (filled: stops
 * at that line; red: flagged); bold D, C = the paper's vectors.
 * Every number comes from scripts/check_geometry.py (illustrative camera d = 6 mm, f = 4 mm):
 *   theta = arctan(6 / 8) = 36.87 deg (half angle)
 *   drone (41.9000, 12.5000) heading north; radius 111.2 m (Algorithm 1);
 *   0.001 deg = 111.2 m N-S, 82.8 m E-W (Algorithm 2)
 *   A in view     C = (33.1, 100.1) m  105.4 m  phi = 18.30 deg  near, shortlisted
 *   B behind      C = (0.0, -89.0) m    89.0 m  phi = 180 deg    near, not shortlisted
 *   C to the side C = (248.3, 22.2) m  249.3 m  phi = 84.88 deg  not near
 * step: pass $clicks (0 cone, 1 citizens, 2 lines 1-2, 3 lines 3-6, 4 Algorithm 2).
 */
import { computed, useId } from 'vue'

const props = withDefaults(defineProps<{ step?: number }>(), { step: 0 })

// One marker id per instance: a shared id would resolve to a hidden slide and lose the arrowhead.
const uid = useId()
const arrows = { '--arrow': `url(#${uid}-k)` }

const K = 0.9 // pixels per metre
const O = { x: 104, y: 196 } // drone
const at = (east: number, north: number) => ({ x: O.x + K * east, y: O.y - K * north })
const A = at(33.1, 100.1)
const B = at(0, -89.0)
const C = at(248.3, 22.2)
const L = 166 // cone length drawn
const sinT = 0.6
const cosT = 0.8 // sin and cos of 36.87 deg
const sinPhi = 33.1 / Math.hypot(33.1, 100.1)
const cosPhi = 100.1 / Math.hypot(33.1, 100.1)
const radius = K * 111.2
const box = { x: O.x - K * 82.8, y: O.y - radius, w: 2 * K * 82.8, h: 2 * radius }

// Pseudocode, abridged from pp. 34-35. reach: citizens that execute the line; stop: those that end there.
type Line = { n: string, code: string, reach: string, stop?: string }
const plain: Line[] = [
  { n: '1', code: 'Dist = Distance(citizen, drone)', reach: 'ABC' },
  { n: '2', code: 'if Dist > VicinityRadius return False', reach: 'ABC', stop: 'C' },
  { n: '3', code: '*D* = Vectorize(drone, drone next)', reach: 'AB' },
  { n: '4', code: '*C* = Vectorize(drone, citizen)', reach: 'AB' },
  { n: '5', code: 'φ = arccos(*D* · *C* / (|*D*| |*C*|))', reach: 'AB' },
  { n: '6', code: 'if φ ≤ θ return True else False', reach: 'AB', stop: 'AB' },
]
const mpc: Line[] = [
  { n: 'M4–M8', code: 'in MPC, for every drone', reach: 'ABC' },
  { n: 'M13', code: 'if NearbyLat, NearbyLong ≤ 0', reach: 'ABC', stop: 'C' },
  { n: 'M14', code: 'φ = arccos(DotP / √NormSquare)', reach: 'AB' },
  { n: 'M15', code: 'if φ ≤ θ shortlist the drone', reach: 'AB', stop: 'AB' },
]
const PITCH = 29
// One box per algorithm: black outline for the plain test, red for the one Privadome runs.
const X = 372
const W = 506
const HEAD = 32
const boxH = (lines: Line[]) => HEAD + lines.length * PITCH + 8
const TOP1 = 8
const TOP2 = TOP1 + boxH(plain) + 14
const rowY = (top: number, i: number) => top + HEAD + 4 + (i + 0.5) * PITCH
const rows = computed(() => [
  // Lines 1-2 appear at step 2, lines 3-6 at step 3, when they are explained.
  ...plain.map((l, i) => ({ ...l, y: rowY(TOP1, i), at: i < 2 ? 2 : 3 }))
    .filter(l => props.step >= l.at).map(l => ({ ...l, now: props.step === l.at })),
  ...(props.step >= 4 ? mpc.map((l, i) => ({ ...l, y: rowY(TOP2, i), now: i === 0 })) : []),
])
const parts = (code: string) => code.split('*').map((text, i) => ({ text, vec: i % 2 === 1 }))
const traceX = { A: 800, B: 830, C: 860 } as const
</script>

<template>
  <svg viewBox="0 0 880 400" class="deck-fov" :style="arrows" role="img" aria-label="Field-of-view test on three citizens, with the lines of Algorithms 1 and 2 that each one reaches">
    <defs>
      <marker :id="`${uid}-k`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0,0 L10,5 L0,10 z" fill="#000000" />
      </marker>
    </defs>

    <!-- Camera cone and heading vector D -->
    <path class="cone" :d="`M${O.x},${O.y} L${O.x - L * sinT},${O.y - L * cosT} L${O.x + L * sinT},${O.y - L * cosT} Z`" />
    <line class="edge" :x1="O.x" :y1="O.y" :x2="O.x - L * sinT" :y2="O.y - L * cosT" />
    <line class="edge" :x1="O.x" :y1="O.y" :x2="O.x + L * sinT" :y2="O.y - L * cosT" />
    <line class="heading" :x1="O.x" :y1="O.y" :x2="O.x" :y2="O.y - 56" />
    <text class="t vec" :x="O.x - 11" :y="O.y - 37" text-anchor="end">D</text>

    <!-- Half-angle theta arc on the uncluttered left side of the cone -->
    <path class="arc" :d="`M${O.x - 62 * sinT},${O.y - 62 * cosT} A62,62 0 0,1 ${O.x},${O.y - 62}`" />
    <text class="t" :x="O.x - 26" :y="O.y - 69" text-anchor="middle">θ</text>

    <!-- Scale bar and parameters -->
    <line class="scale" x1="8" y1="382" :x2="8 + 100 * K" y2="382" />
    <text class="t" x="8" y="368">100 m</text>
    <text class="t" x="124" y="386">θ = 36.9°, {{ step >= 4 ? '|Δ| ≤ 0.001°' : 'radius 111 m' }}</text>

    <!-- Vicinity: radius in Algorithm 1, latitude and longitude thresholds in Algorithm 2 -->
    <circle v-if="step === 2 || step === 3" class="vic" :cx="O.x" :cy="O.y" :r="radius" />
    <rect v-if="step >= 4" class="vic" :x="box.x" :y="box.y" :width="box.w" :height="box.h" />
    <text v-if="step >= 2" class="t strong" :x="C.x" :y="C.y + 40" text-anchor="middle">too far</text>

    <!-- Angle test: rays and phi -->
    <g v-if="step >= 3">
      <line class="ray yes-line" :x1="O.x" :y1="O.y" :x2="A.x" :y2="A.y" />
      <path class="arc yes-arc" :d="`M${O.x},${O.y - 50} A50,50 0 0,1 ${O.x + 50 * sinPhi},${O.y - 50 * cosPhi}`" />
      <text class="t yes-text" :x="O.x" y="46" text-anchor="middle">φ = 18°, in view</text>
      <line class="ray" :x1="O.x" :y1="O.y" :x2="B.x" :y2="B.y" />
      <text class="t strong" :x="O.x" y="324" text-anchor="middle">φ = 180°</text>
    </g>

    <!-- Drone marker -->
    <rect class="drone" :x="O.x - 9" :y="O.y - 9" width="18" height="18" />
    <text class="t" :x="O.x + 11" :y="O.y + 25">drone</text>

    <!-- Citizens (painted on top of rays) -->
    <g v-if="step >= 1">
      <g :class="['person', { yes: step >= 3 }]">
        <circle :cx="A.x" :cy="A.y" r="13" /><text :x="A.x" :y="A.y + 1">A</text>
      </g>
      <g :class="['person', { no: step >= 3 }]">
        <circle :cx="B.x" :cy="B.y" r="13" /><text :x="B.x" :y="B.y + 1">B</text>
      </g>
      <g :class="['person', { no: step >= 2 }]">
        <circle :cx="C.x" :cy="C.y" r="13" /><text :x="C.x" :y="C.y + 1">C</text>
      </g>
    </g>

    <!-- Pseudocode with the citizens that reach each line -->
    <g v-if="step >= 2" class="algo">
      <rect class="head" :x="X" :y="TOP1" :width="W" :height="HEAD" />
      <rect class="frame" :x="X" :y="TOP1" :width="W" :height="boxH(plain)" />
      <text class="t mid strong" :x="X + 12" :y="TOP1 + HEAD / 2">Algorithm 1: in the clear</text>
      <text class="t mid" :x="X + W - 6" :y="TOP1 + HEAD / 2" text-anchor="end">reached by</text>
    </g>
    <g v-if="step >= 4" class="algo mpc">
      <rect class="head" :x="X" :y="TOP2" :width="W" :height="HEAD" />
      <rect class="frame" :x="X" :y="TOP2" :width="W" :height="boxH(mpc)" />
      <text class="t mid strong" :x="X + 12" :y="TOP2 + HEAD / 2">Algorithm 2: with MPC</text>
      <text class="t mid" :x="X + W - 6" :y="TOP2 + HEAD / 2" text-anchor="end">reached by</text>
    </g>
    <g v-for="r in rows" :key="r.n">
      <rect v-if="r.now" class="band" :x="X + 4" :y="r.y - PITCH / 2" :width="W - 8" :height="PITCH + 0.5" />
      <text class="t mid" :x="X + 12" :y="r.y">{{ r.n }}</text>
      <text class="t mid" :x="X + (r.n.length > 3 ? 92 : r.n.length > 1 ? 62 : 36)" :y="r.y"><tspan v-for="(p, i) in parts(r.code)" :key="i" :class="{ vec: p.vec }">{{ p.text }}</tspan></text>
      <g v-for="c in r.reach" :key="c" :class="['person small', { yes: r.stop?.includes(c) && c === 'A', no: r.stop?.includes(c) && c !== 'A' }]">
        <circle :cx="traceX[c as 'A' | 'B' | 'C']" :cy="r.y" r="12.5" />
        <text :x="traceX[c as 'A' | 'B' | 'C']" :y="r.y + 1">{{ c }}</text>
      </g>
    </g>
  </svg>
</template>

<style scoped>
.deck-fov {
  width: 100%;
  height: auto;
  overflow: visible;
}
.t {
  font-size: 20.5px;
  fill: #000000;
  white-space: pre;
}
.mid {
  dominant-baseline: central;
}
.vec,
.strong {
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
  marker-end: var(--arrow);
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
.band {
  fill: #d7d3c7;
}
.algo .frame {
  fill: none;
  stroke: #000000;
  stroke-width: 2;
}
.algo .head {
  fill: #aaa38e;
}
.algo.mpc .frame {
  stroke: #822433;
  stroke-width: 3;
}
.algo.mpc .head {
  fill: #822433;
}
.algo.mpc .t {
  fill: #ffffff;
}
.person circle {
  fill: #ffffff;
  stroke: #000000;
  stroke-width: 2.5;
}
.person.small circle {
  stroke-width: 1.5;
}
.person text {
  font-size: 20.5px;
  font-weight: 600;
  fill: #000000;
  text-anchor: middle;
  dominant-baseline: central;
}
.person.yes circle {
  fill: #822433;
  stroke: #822433;
}
.person.yes text {
  fill: #ffffff;
}
.person.no circle {
  fill: #aaa38e;
}
.ray {
  stroke: #000000;
  stroke-width: 2.5;
  stroke-dasharray: 6 5;
}
.yes-line {
  stroke: #822433;
}
.yes-text {
  fill: #822433;
  font-weight: 600;
}
</style>
