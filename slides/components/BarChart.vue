<script setup lang="ts">
/*
 * Minimal bar chart: one series, value printed on each bar, optional error bars (top and bottom caps).
 * Axis title above the plot, category axis title below (Lafferty: label axes, show the data).
 * Category labels may contain '\n' for two or three lines.
 */
import { computed } from 'vue'

const props = withDefaults(defineProps<{
  title: string
  xlabel?: string
  categories: string[]
  values: number[]
  labels: string[]
  errors?: number[]
  max: number
  highlight?: number
}>(), { xlabel: '', errors: () => [], highlight: -1 })

const X0 = 10
const X1 = 276
const Y0 = 60
const Y1 = 262

const bars = computed(() => {
  const n = props.values.length
  const step = (X1 - X0) / n
  const w = Math.min(46, step * 0.62)
  return props.values.map((v, i) => {
    const h = (v / props.max) * (Y1 - Y0)
    const e = props.errors[i] ?? 0
    return {
      cx: X0 + step * (i + 0.5),
      w,
      y: Y1 - h,
      h,
      eTop: Y1 - ((v + e) / props.max) * (Y1 - Y0),
      eBot: Y1 - (Math.max(v - e, 0) / props.max) * (Y1 - Y0),
      hasErr: e > 0,
      label: props.labels[i],
      cat: props.categories[i].split('\n'),
      hi: i === props.highlight,
    }
  })
})
</script>

<template>
  <svg viewBox="0 0 280 362" class="deck-bar" role="img" :aria-label="title">
    <text class="title" x="0" y="24">{{ title }}</text>
    <line class="axis" :x1="X0" :y1="Y1" :x2="X1" :y2="Y1" />
    <g v-for="(b, i) in bars" :key="i">
      <rect :class="['bar', { hi: b.hi }]" :x="b.cx - b.w / 2" :y="b.y" :width="b.w" :height="b.h" />
      <g v-if="b.hasErr" class="err">
        <line :x1="b.cx" :y1="b.eTop" :x2="b.cx" :y2="b.eBot" />
        <line :x1="b.cx - 6" :y1="b.eTop" :x2="b.cx + 6" :y2="b.eTop" />
        <line :x1="b.cx - 6" :y1="b.eBot" :x2="b.cx + 6" :y2="b.eBot" />
      </g>
      <text :class="['val', { hi: b.hi }]" :x="b.cx" :y="Math.min(b.y, b.eTop) - 8">{{ b.label }}</text>
      <text v-for="(line, j) in b.cat" :key="j" class="cat" :x="b.cx" :y="Y1 + 24 + j * 21">{{ line }}</text>
    </g>
    <text class="xlabel" :x="(X0 + X1) / 2" y="356">{{ xlabel }}</text>
  </svg>
</template>

<style scoped>
.deck-bar {
  width: 100%;
  height: auto;
  overflow: visible;
}
.title {
  font-size: 22px;
  font-weight: 600;
  fill: #000000;
}
.axis {
  stroke: #000000;
  stroke-width: 2;
}
.bar {
  fill: #aaa38e;
  stroke: #000000;
  stroke-width: 1.5;
}
.bar.hi {
  fill: #822433;
  stroke: #822433;
}
.err line {
  stroke: #000000;
  stroke-width: 2;
}
.val {
  font-size: 21px;
  text-anchor: middle;
  fill: #000000;
}
.val.hi {
  font-weight: 600;
  fill: #822433;
}
.cat {
  font-size: 21px;
  text-anchor: middle;
  fill: #000000;
}
.xlabel {
  font-size: 21px;
  text-anchor: middle;
  fill: #000000;
}
</style>
