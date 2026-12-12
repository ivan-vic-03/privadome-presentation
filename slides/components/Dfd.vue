<script setup lang="ts">
/*
 * Our data flow diagram of the scenario (analysis/dfd.md), in the course notation:
 * rectangle = external entity, rounded box = process, cylinder = data store,
 * arrow = data flow, dashed box = trust boundary ("Threat Modeling and Secure Design" slide 5, "Drones" slide 8).
 *
 * mode 'build'    : slide 3, the scenario assembled step by step
 * mode 'threats'  : slide 4, LINDDUN (circles) and STRIDE (squares) badges, analysis/linddun.md and stride.md
 * mode 'solution' : slide 8, what Privadome adds, in Rosso Sapienza
 * step            : pass $clicks from the slide
 */
import { computed, useId } from 'vue'

const props = withDefaults(defineProps<{ mode?: 'build' | 'threats' | 'solution', step?: number }>(), {
  mode: 'build',
  step: 0,
})

// One marker id per instance: a shared id would resolve to a hidden slide and lose the arrowheads.
const uid = useId()
const arrows = { '--arrow-k': `url(#${uid}-k)`, '--arrow-r': `url(#${uid}-r)` }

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

// Drone trust boundary adapts to mode so slides 3 and 4 have no empty lower half.
const droneBoundHeight = computed(() => {
  if (props.mode === 'solution') return 342
  if (props.mode === 'threats') return 208
  return 166
})

// Cylinder (data store) outline: full top ellipse, sides, front bottom arc.
function cyl(x: number, y: number, w: number, h: number): string {
  const rx = w / 2
  const ry = 8
  return `M${x},${y + ry} a${rx},${ry} 0 0,0 ${w},0 a${rx},${ry} 0 0,0 ${-w},0 `
    + `v${h - 2 * ry} a${rx},${ry} 0 0,0 ${w},0 v${-(h - 2 * ry)}`
}

// LINDDUN (circle) and STRIDE (square) badges matching the starred rows of analysis/linddun.md and stride.md.
type Status = 'addressed' | 'partly' | 'not'
const linddun: { id: string, x: number, y: number, s: Status }[] = [
  { id: 'U', x: 12, y: 132, s: 'addressed' }, // U1: bystander unaware, cannot object
  { id: 'I', x: 184, y: 118, s: 'partly' }, // I1: faces identify bystanders
  { id: 'DD', x: 530, y: 196, s: 'partly' }, // DD1: raw video stored or uploaded
  { id: 'NC', x: 632, y: 348, s: 'partly' }, // NC1: operator breaks promises
]
const query: { id: string, x: number, y: number, s: Status }[] = [
  { id: 'L', x: 392, y: 22, s: 'partly' }, // L1: queries linked into a trace
  { id: 'D', x: 444, y: 22, s: 'addressed' }, // D1: regulator detects that drones are near
  { id: 'DD', x: 496, y: 22, s: 'addressed' }, // DD3: citizen location disclosed to regulator
]
const stride: { id: string, x: number, s: Status }[] = [
  { id: 'T', x: 358, s: 'partly' }, // T1: normal world changed after attestation (TOCTOU)
  { id: 'I', x: 402, s: 'not' }, // I1: ROS app bypasses SROS or uses a covert bit
  { id: 'E', x: 446, s: 'not' }, // E1: zero-day in kernel, ROS 2 or SROS
]
</script>

<template>
  <svg viewBox="0 0 880 400" class="deck-dfd" :class="{ muted }" :style="arrows" role="img" aria-label="Data flow diagram of the delivery-drone scenario">
    <defs>
      <marker :id="`${uid}-k`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#000000" />
      </marker>
      <marker :id="`${uid}-r`" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" fill="#822433" />
      </marker>
    </defs>

    <!-- Trust boundaries -->
    <g v-if="shown.has('bounds')" class="base">
      <rect class="bound" x="244" y="52" width="350" :height="droneBoundHeight" />
      <text class="blabel" x="256" y="73">Drone (operator)</text>
      <rect class="bound" x="618" y="52" width="256" height="166" />
      <text class="blabel" x="630" y="73">Regulatory authority</text>
      <rect class="bound" x="618" y="230" width="256" height="94" />
      <text class="blabel" x="630" y="251">Operator cloud</text>
    </g>

    <!-- Bystander filmed by the drone camera; the apps consume the video -->
    <g v-if="shown.has('base0')" class="base">
      <rect class="el" x="6" y="144" width="140" height="50" />
      <text class="lbl" x="76" y="169">Bystander</text>
      <rect class="el" x="250" y="144" width="84" height="50" rx="18" />
      <text class="lbl" x="292" y="169">Camera</text>
      <rect class="el" x="382" y="144" width="76" height="50" rx="18" />
      <text class="lbl" x="420" y="169">Apps</text>
      <line class="flow" x1="146" y1="169" x2="248" y2="169" />
      <text class="flbl" x="182" y="159" text-anchor="middle">image</text>
      <!-- Direct raw feed (flow F9): PD-ROS replaces it with camera, sanitizer, apps (p. 38, Figure 5) -->
      <g v-if="!shown.has('ros')">
        <line class="flow" x1="334" y1="169" x2="380" y2="169" />
        <text class="flbl" x="355" y="155" text-anchor="middle">raw</text>
      </g>
    </g>

    <!-- Footage to the operator cloud, then external entity Delivery company -->
    <g v-if="shown.has('base1')" class="base">
      <path class="el" :d="cyl(652, 258, 148, 56)" />
      <text class="lbl" x="726" y="292">Footage</text>
      <rect class="el" x="632" y="348" width="228" height="46" />
      <text class="lbl" x="746" y="371">Delivery company</text>
      <polyline class="flow" points="458,169 605,169 605,286 650,286" />
      <line class="flow" x1="726" y1="314" x2="726" y2="346" />
      <text class="flbl" x="742" y="343">video</text>
    </g>
    <text v-if="shown.has('base1') && !shown.has('ros')" class="flbl" x="530" y="159" text-anchor="middle">raw video</text>
    <text v-if="shown.has('ros')" class="flbl add-text" x="530" y="159" text-anchor="middle">blurred</text>

    <!-- Location reporting to the regulator -->
    <g v-if="shown.has('base2')" class="base">
      <rect class="el" x="250" y="80" width="180" height="50" rx="18" />
      <text class="lbl" x="340" y="105">Location report</text>
      <rect class="el" x="644" y="80" width="164" height="46" rx="18" />
      <text class="lbl" x="726" y="103">Regulator</text>
      <path class="el" :d="cyl(634, 158, 184, 54)" />
      <text class="lbl" x="726" y="191">Drone locations</text>
      <line class="flow" x1="430" y1="105" x2="642" y2="105" />
      <text class="flbl" x="518" y="95" text-anchor="middle">ID, position</text>
      <line class="flow" x1="726" y1="126" x2="726" y2="156" />
      <text class="flbl" x="742" y="148">log</text>
    </g>

    <!-- Privadome: PD-MPC on the citizen's phone -->
    <g v-if="shown.has('mpc')" class="add">
      <rect class="bound" x="6" y="274" width="194" height="120" />
      <text class="blabel" x="16" y="296">Phone</text>
      <text class="tag" x="190" y="296" text-anchor="end">PD-MPC</text>
      <rect class="el" x="18" y="318" width="170" height="52" rx="18" />
      <text class="lbl" x="103" y="344">Citizen app</text>
      <line class="flow" x1="88" y1="194" x2="88" y2="316" />
      <text class="flbl" x="98" y="242">location</text>
      <polyline class="flow both" points="188,334 226,334 226,26 848,26 848,105 810,105" />
      <text class="flbl" x="246" y="18">secret shares only</text>
    </g>

    <!-- Privadome: PD-ROS in the drone's secure world -->
    <g v-if="shown.has('ros')" class="add">
      <text class="tag" x="584" y="236" text-anchor="end">PD-ROS</text>
      <rect class="bound" x="254" y="244" width="332" height="136" />
      <text class="blabel" x="576" y="265" text-anchor="end">Secure world</text>
      <rect class="el" x="264" y="274" width="152" height="54" rx="18" />
      <text class="lbl" x="340" y="290">Sanitizer</text>
      <text class="lbl" x="340" y="312">+ logger</text>
      <path class="el" :d="cyl(466, 274, 112, 56)" />
      <text class="lbl" x="522" y="308">Audit trail</text>
      <line class="flow" x1="292" y1="194" x2="292" y2="272" />
      <text class="flbl" x="302" y="226">raw</text>
      <line class="flow" x1="399" y1="274" x2="399" y2="196" />
      <text class="flbl" x="415" y="228">blurred</text>
      <line :class="['flow', { both: shown.has('audit') }]" x1="418" y1="302" x2="464" y2="302" />
    </g>

    <!-- Privadome: audit request to the logger, which signs and sends the trail (Figure 5, p. 38; flow F8) -->
    <g v-if="shown.has('audit')" class="add">
      <polyline class="flow both" points="190,358 340,358 340,330" />
      <text class="flbl" x="354" y="358">signed trail</text>
    </g>

    <!-- Threats: a naive query would send the citizen's location to the regulator -->
    <g v-if="shown.has('query')" class="threat">
      <polyline class="hazard" points="76,144 76,22 848,22 848,105 810,105" />
      <polyline class="flow" points="76,144 76,22 848,22 848,105 810,105" />
      <rect class="pill" x="104" y="6" width="234" height="32" rx="4" />
      <text class="flbl pill-text" x="221" y="23">query: "my location"</text>
    </g>

    <!-- Threat badges -->
    <g v-if="shown.has('linddun')">
      <g v-for="b in linddun" :key="`l-${b.id}-${b.x}`" :class="['badge', b.s]">
        <circle :cx="b.x" :cy="b.y" r="19" />
        <text :x="b.x" :y="b.y + 1">{{ b.id }}</text>
      </g>
      <g class="legend">
        <g class="badge addressed"><circle cx="22" cy="284" r="12" /></g>
        <text x="44" y="291">addressed</text>
        <g class="badge partly"><circle cx="22" cy="318" r="12" /></g>
        <text x="44" y="325">partly</text>
        <g class="badge not"><circle cx="22" cy="352" r="12" /></g>
        <text x="44" y="359">not addressed</text>
        <text x="10" y="390">○ LINDDUN</text>
        <text x="132" y="390">□ STRIDE</text>
      </g>
    </g>
    <g v-if="shown.has('query')">
      <g v-for="b in query" :key="`q-${b.id}-${b.x}`" :class="['badge', b.s]">
        <circle :cx="b.x" :cy="b.y" r="19" />
        <text :x="b.x" :y="b.y + 1">{{ b.id }}</text>
      </g>
    </g>
    <g v-if="shown.has('stride')">
      <g v-for="b in stride" :key="`s-${b.id}`" :class="['badge', b.s]">
        <rect :x="b.x" y="208" width="36" height="36" />
        <text :x="b.x + 18" y="227">{{ b.id }}</text>
      </g>
    </g>
  </svg>
</template>

<style scoped>
.deck-dfd {
  width: 100%;
  height: auto;
  margin-top: 10px;
  overflow: visible;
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
.blabel {
  font-size: 20.5px;
  font-style: italic;
  fill: #000000;
}

/* Solution mode: the existing system steps back (warm-grey fill, thin lines), Privadome's additions are red. */
.muted .base .el {
  fill: #d7d3c7;
  stroke-width: 1.5;
}
.muted .base .bound,
.muted .base .flow {
  stroke-width: 1.5;
}
.add .el,
.add .bound {
  stroke: #822433;
  stroke-width: 3;
}
.add .flow {
  stroke: #822433;
  stroke-width: 3;
  marker-end: var(--arrow-r);
}
.add .flow.both {
  marker-start: var(--arrow-r);
}
.add .lbl,
.add .flbl,
.add .blabel,
.add-text {
  fill: #822433;
  font-weight: 600;
}
.tag {
  font-size: 20.5px;
  font-weight: 600;
  fill: #822433;
}

/* Threats: black dashes on a gold band; label in a solid gold pill for crisp readability. */
.threat .hazard {
  fill: none;
  stroke: #d7a900;
  stroke-width: 10;
}
.threat .flow {
  stroke-width: 2.5;
  stroke-dasharray: 10 6;
}
.threat .pill {
  fill: #d7a900;
  stroke: #000000;
  stroke-width: 1.5;
}
.threat .pill-text {
  font-weight: 600;
  text-anchor: middle;
  dominant-baseline: central;
}
.badge circle,
.badge rect {
  stroke-width: 3;
}
.badge text {
  font-size: 20.5px;
  font-weight: 600;
  text-anchor: middle;
  dominant-baseline: central;
}
.badge.addressed circle,
.badge.addressed rect {
  fill: #822433;
  stroke: #822433;
}
.badge.addressed text {
  fill: #ffffff;
}
.badge.partly circle,
.badge.partly rect {
  fill: #ffffff;
  stroke: #822433;
}
.badge.partly text {
  fill: #822433;
}
.badge.not circle,
.badge.not rect {
  fill: #d7a900;
  stroke: #000000;
}
.badge.not text {
  fill: #000000;
}
.legend text {
  font-size: 20.5px;
  fill: #000000;
}
</style>
