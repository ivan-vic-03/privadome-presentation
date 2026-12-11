<script setup lang="ts">
/*
 * Persistent slide footer (hidden on the cover slide):
 * - left/center: 6-part assignment timeline highlighting the active section (content slides)
 *   or a Backup label (backup slides);
 * - right: slide counter <current>/<main-total> on main slides, B<k>/<backup-total> on backups.
 */
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

const SECTIONS = [
  'Intro',
  'Scenario & DFD',
  'Threats',
  'Problem',
  'Solution',
  'Results & Limits',
] as const

const { $page, $frontmatter, $nav } = useSlideContext()

const isBackup = computed(() => Boolean($frontmatter?.backup))
const isEnd = computed(() => Boolean($frontmatter?.end))
const activeSection = computed(() => ($frontmatter?.section as string | undefined) ?? '')
const activeIndex = computed(() => SECTIONS.indexOf(activeSection.value as typeof SECTIONS[number]))

const mainTotal = computed(() =>
  $nav.value.slides.filter(s => !s.meta?.slide?.frontmatter?.backup).length,
)
const backupTotal = computed(() =>
  $nav.value.slides.filter(s => Boolean(s.meta?.slide?.frontmatter?.backup)).length,
)

const counterText = computed(() => {
  if (isBackup.value)
    return `B${$page.value - mainTotal.value}/${backupTotal.value}`
  return `${$page.value}/${mainTotal.value}`
})
</script>

<template>
  <footer v-if="$page > 1" class="deck-footer" aria-label="Presentation progress and slide number">
    <nav v-if="!isBackup && !isEnd && activeIndex >= 0" class="deck-timeline" aria-label="Presentation sections">
      <div
        v-for="(sec, i) in SECTIONS"
        :key="sec"
        class="deck-step"
        :class="{ active: i === activeIndex, done: i < activeIndex }"
      >
        <span class="deck-dot" aria-hidden="true" />
        <span class="deck-step-label">{{ sec }}</span>
      </div>
    </nav>
    <div v-else-if="isBackup" class="deck-backup-tag">Backup</div>
    <div v-else class="deck-spacer" />

    <div class="deck-page">{{ counterText }}</div>
  </footer>
</template>

<style scoped>
.deck-footer {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 28px;
  z-index: 10;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px 0 56px;
  background: #ffffff;
  border-top: 1px solid #d7d3c7;
  font-family: 'Open Sans', Arial, sans-serif;
  color: #000000;
}
.deck-timeline {
  display: flex;
  align-items: center;
  gap: 20px;
  height: 100%;
}
.deck-step {
  position: relative;
  display: flex;
  align-items: center;
  gap: 6px;
  height: 100%;
  font-size: 13px;
  font-weight: 300;
  color: #000000;
}
.deck-step.done {
  font-weight: 400;
}
.deck-step.active {
  font-weight: 600;
  color: #822433;
}
.deck-step.active::before {
  content: '';
  position: absolute;
  top: -1px;
  left: 0;
  right: 0;
  height: 3px;
  background: #822433;
}
.deck-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  border: 1.5px solid #000000;
  background: #ffffff;
  flex-shrink: 0;
}
.deck-step.done .deck-dot {
  border-color: #822433;
  background: #822433;
}
.deck-step.active .deck-dot {
  width: 8px;
  height: 8px;
  border-color: #822433;
  background: #822433;
}
.deck-backup-tag {
  font-size: 13px;
  font-weight: 600;
  color: #822433;
}
.deck-spacer {
  flex: 1;
}
.deck-page {
  font-size: 14px;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  color: #000000;
  white-space: nowrap;
}
</style>
