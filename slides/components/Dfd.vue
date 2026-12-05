<script setup lang="ts">
/*
 * Our data flow diagram of the scenario (analysis/dfd.md), in the course notation:
 * rectangle = external entity, rounded box = process, cylinder = data store,
 * arrow = data flow, dashed box = trust boundary (lesson 11 slide 5, lesson 12 slide 8).
 *
 * mode 'build'    : slide 3, the scenario assembled step by step
 * mode 'threats'  : slide 4, LINDDUN (circles) and STRIDE (squares) badges, analysis/linddun.md and stride.md
 * mode 'solution' : slide 6, what Privadome adds, in blue
 * step            : pass $clicks from the slide
 */
import { computed } from 'vue'

const props = withDefaults(defineProps<{ mode?: 'build' | 'threats' | 'solution', step?: number }>(), {
  mode: 'build',
  step: 0,
})

const shown = computed(() => {
  const s = new Set<string>()
  const st = props.step
  if (props.mode === 'build') {
    s.add('base0')
    if (st >= 1) s.add('base1')
    if (st >= 2) s.add('base2')
    if (st >= 3) s.add('bounds')
    return s
  }
  for (const g of ['base0', 'base1', 'base2', 'bounds']) s.add(g)
  if (props.mode === 'threats') {
    if (st >= 1) s.add('linddun')
    if (st >= 2) s.add('query')
    if (st >= 3) s.add('stride')
  }
  else {
    if (st >= 1) s.add('mpc')
    if (st >= 2) s.add('ros')
    if (st >= 3) s.add('audit')
  }
  return s
})

const muted = computed(() => props.mode === 'solution')

// Cylinder (data store) outline: full top ellipse, sides, front bottom arc.
function cyl(x: number, y: number, w: number, h: number): string {
  const rx = w / 2
  const ry = 9
  return `M${x},${y + ry} a${rx},${ry} 0 0,0 ${w},0 a${rx},${ry} 0 0,0 ${-w},0 `
    + `v${h - 2 * ry} a${rx},${ry} 0 0,0 ${w},0 v${-(h - 2 * ry)}`
}

// LINDDUN (circle) and STRIDE (square) badges with the status of analysis/linddun.md and stride.md.
type Status = 'addressed' | 'partly' | 'not'
const linddun: { id: string, x: number, y: number, s: Status }[] = [
  { id: 'U', x: 24, y: 150, s: 'addressed' }, // U1: bystander unaware, cannot object
  { id: 'I', x: 210, y: 132, s: 'partly' }, // I1: faces identify bystanders
  { id: 'DD', x: 505, y: 205, s: 'partly' }, // DD1: raw video stored or uploaded
  { id: 'NC', x: 642, y: 352, s: 'partly' }, // NC1: operator breaks promises
]
const query: { id: string, x: number, y: number, s: Status }[] = [
  { id: 'L', x: 380, y: 20, s: 'partly' }, // L1: queries linked into a trace
  { id: 'D', x: 430, y: 20, s: 'addressed' }, // D1: regulator detects that drones are near
  { id: 'DD', x: 480, y: 20, s: 'addressed' }, // DD3: citizen location disclosed to regulator
]
const stride: { id: string, x: number, s: Status }[] = [
  { id: 'T', x: 250, s: 'partly' }, // T1: normal world changed after attestation (TOCTOU)
  { id: 'I', x: 292, s: 'not' }, // I1: ROS app bypasses SROS or uses a covert bit
  { id: 'E', x: 334, s: 'not' }, // E1: zero-day in kernel, ROS 2 or SROS
]
</script>

<template>
  <svg viewBox="0 0 880 420" class="pd-dfd" :class="{ muted }" role="img" aria-label="Data flow diagram of the delivery-drone scenario">
    <defs>
      <marker id="pdA-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#111111" />
      </marker>
      <marker id="pdA-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#555555" />
      </marker>
      <marker id="pdA-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#1d4ed8" />
      </marker>
      <marker id="pdA-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#c2410c" />
      </marker>
    </defs>

    <!-- Trust boundaries -->
    <g v-if="shown.has('bounds')" class="base">
      <rect class="bound" x="220" y="40" width="360" height="370" />
      <text class="blabel" x="232" y="60">Drone (operator)</text>
      <rect class="bound" x="610" y="40" width="265" height="175" />
      <text class="blabel" x="620" y="60">Regulatory authority</text>
      <rect class="bound" x="610" y="228" width="265" height="182" />
      <text class="blabel" x="620" y="250">Operator cloud</text>
    </g>

    <!-- Bystander films by the drone camera -->
    <g v-if="shown.has('base0')" class="base">
      <rect class="el" x="10" y="150" width="150" height="56" />
      <text class="lbl" x="85" y="178">Bystander</text>
      <rect class="el" x="240" y="150" width="180" height="56" rx="18" />
      <text class="lbl" x="330" y="178">Camera + apps</text>
      <line class="flow" x1="160" y1="178" x2="238" y2="178" />
      <text class="flbl" x="165" y="168">image</text>
    </g>

    <!-- Footage to the operator -->
    <g v-if="shown.has('base1')" class="base">
      <path class="el" :d="cyl(625, 262, 130, 60)" />
      <text class="lbl" x="690" y="300">Footage</text>
      <rect class="el" x="640" y="352" width="220" height="48" />
      <text class="lbl" x="750" y="376">Delivery company</text>
      <polyline class="flow" points="420,178 595,178 595,297 623,297" />
      <line class="flow" x1="690" y1="322" x2="690" y2="350" />
    </g>
    <text v-if="shown.has('base1') && !shown.has('ros')" class="flbl" x="505" y="166" text-anchor="middle">raw video</text>
    <text v-if="shown.has('ros')" class="flbl add-text" x="505" y="166" text-anchor="middle">blurred video</text>

    <!-- Location reporting to the regulator -->
    <g v-if="shown.has('base2')" class="base">
      <rect class="el" x="240" y="70" width="180" height="56" rx="18" />
      <text class="lbl" x="330" y="98">Location report</text>
      <rect class="el" x="630" y="70" width="160" height="56" rx="18" />
      <text class="lbl" x="710" y="98">Regulator</text>
      <path class="el" :d="cyl(630, 146, 170, 60)" />
      <text class="lbl" x="715" y="184">Drone locations</text>
      <line class="flow" x1="420" y1="98" x2="628" y2="98" />
      <text class="flbl" x="525" y="88" text-anchor="middle">ID, position</text>
      <line class="flow" x1="710" y1="126" x2="710" y2="144" />
    </g>

    <!-- Privadome: PD-MPC on the citizen's phone -->
    <g v-if="shown.has('mpc')" class="add">
      <text class="tag" x="8" y="280">PD-MPC</text>
      <rect class="bound" x="5" y="290" width="195" height="120" />
      <text class="blabel" x="15" y="312">Phone</text>
      <rect class="el" x="20" y="330" width="165" height="56" rx="18" />
      <text class="lbl" x="102" y="358">Citizen app</text>
      <line class="flow" x1="85" y1="206" x2="85" y2="328" />
      <text class="flbl" x="93" y="252">location</text>
      <polyline class="flow both" points="185,350 213,350 213,20 850,20 850,98 792,98" />
      <text class="flbl" x="236" y="14">secret shares only</text>
    </g>

    <!-- Privadome: PD-ROS in the drone's secure world -->
    <g v-if="shown.has('ros')" class="add">
      <text class="tag" x="500" y="284">PD-ROS</text>
      <rect class="bound" x="290" y="262" width="285" height="140" />
      <text class="blabel" x="300" y="394">Secure world</text>
      <rect class="el" x="300" y="300" width="135" height="56" rx="18" />
      <text class="lbl" x="367" y="328">Sanitizer</text>
      <path class="el" :d="cyl(455, 294, 115, 70)" />
      <text class="lbl" x="512" y="336">Audit trail</text>
      <line class="flow" x1="330" y1="206" x2="330" y2="298" />
      <text class="flbl" x="338" y="246">frames</text>
      <line class="flow" x1="405" y1="300" x2="405" y2="208" />
      <text class="flbl" x="413" y="246">blurred</text>
      <line class="flow" x1="435" y1="328" x2="453" y2="328" />
    </g>

    <!-- Privadome: audit request and signed trail -->
    <g v-if="shown.has('audit')" class="add">
      <polyline class="flow both" points="185,372 260,372 260,345 298,345" />
      <text class="flbl" x="228" y="398">audit</text>
    </g>

    <!-- Threats: a naive query would send the citizen's location to the regulator -->
    <g v-if="shown.has('query')" class="threat">
      <polyline class="flow" points="85,150 85,20 850,20 850,98 792,98" />
      <text class="flbl" x="110" y="14">query: "my location"</text>
    </g>

    <!-- Threat badges -->
    <g v-if="shown.has('linddun')">
      <g v-for="b in linddun" :key="`l-${b.id}-${b.x}`" :class="['badge', b.s]">
        <circle :cx="b.x" :cy="b.y" r="20" />
        <text :x="b.x" :y="b.y + 1">{{ b.id }}</text>
      </g>
      <g class="legend">
        <g class="badge addressed"><circle cx="24" cy="318" r="12" /></g>
        <text x="44" y="324">addressed</text>
        <g class="badge partly"><circle cx="24" cy="350" r="12" /></g>
        <text x="44" y="356">partly</text>
        <g class="badge not"><circle cx="24" cy="382" r="12" /></g>
        <text x="44" y="388">not addressed</text>
        <text x="12" y="414">○ LINDDUN   □ STRIDE</text>
      </g>
    </g>
    <g v-if="shown.has('query')">
      <g v-for="b in query" :key="`q-${b.id}-${b.x}`" :class="['badge', b.s]">
        <circle :cx="b.x" :cy="b.y" r="20" />
        <text :x="b.x" :y="b.y + 1">{{ b.id }}</text>
      </g>
    </g>
    <g v-if="shown.has('stride')">
      <g v-for="b in stride" :key="`s-${b.id}`" :class="['badge', b.s]">
        <rect :x="b.x" y="214" width="36" height="36" />
        <text :x="b.x + 18" y="233">{{ b.id }}</text>
      </g>
    </g>
  </svg>
</template>

<style scoped>
.pd-dfd {
  width: 100%;
  height: auto;
  overflow: visible;
}
.el {
  fill: #ffffff;
  stroke: #111111;
  stroke-width: 2.5;
}
.lbl {
  font-size: 20px;
  fill: #111111;
  text-anchor: middle;
  dominant-baseline: central;
}
.flow {
  fill: none;
  stroke: #111111;
  stroke-width: 2.5;
  marker-end: url(#pdA-k);
}
.flbl {
  font-size: 18px;
  fill: #111111;
}
.bound {
  fill: none;
  stroke: #111111;
  stroke-width: 2;
  stroke-dasharray: 8 6;
}
.blabel {
  font-size: 18px;
  font-style: italic;
  fill: #111111;
}

/* Solution mode: the existing system steps back, Privadome's additions are blue. */
.muted .base .el,
.muted .base .bound {
  stroke: #555555;
}
.muted .base .flow {
  stroke: #555555;
  marker-end: url(#pdA-m);
}
.muted .base .lbl,
.muted .base .flbl,
.muted .base .blabel {
  fill: #3a3a3a;
}
.add .el,
.add .bound {
  stroke: #1d4ed8;
  stroke-width: 3;
}
.add .flow {
  stroke: #1d4ed8;
  stroke-width: 3;
  marker-end: url(#pdA-b);
}
.add .flow.both {
  marker-start: url(#pdA-b);
}
.add .lbl,
.add .flbl,
.add .blabel,
.add-text {
  fill: #1d4ed8;
  font-weight: 700;
}
.tag {
  font-size: 20px;
  font-weight: 700;
  fill: #1d4ed8;
}

/* Threats */
.threat .flow {
  stroke: #c2410c;
  stroke-width: 3;
  stroke-dasharray: 10 6;
  marker-end: url(#pdA-o);
}
.threat .flbl {
  fill: #c2410c;
  font-weight: 700;
}
.badge circle,
.badge rect {
  stroke-width: 3;
}
.badge text {
  font-size: 18px;
  font-weight: 700;
  text-anchor: middle;
  dominant-baseline: central;
}
.badge.addressed circle,
.badge.addressed rect {
  fill: #1d4ed8;
  stroke: #1d4ed8;
}
.badge.addressed text {
  fill: #ffffff;
}
.badge.partly circle,
.badge.partly rect {
  fill: #ffffff;
  stroke: #1d4ed8;
}
.badge.partly text {
  fill: #1d4ed8;
}
.badge.not circle,
.badge.not rect {
  fill: #c2410c;
  stroke: #c2410c;
}
.badge.not text {
  fill: #ffffff;
}
.legend text {
  font-size: 18px;
  fill: #111111;
}
</style>
