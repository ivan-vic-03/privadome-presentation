<script setup lang="ts">
// Slide number in the lower-right corner, so questions can name a slide.
</script>

<template>
  <div v-if="$page > 1" class="deck-page">{{ $page }}</div>
</template>

<style scoped>
.deck-page {
  position: absolute;
  right: 24px;
  bottom: 14px;
  font-size: 14px;
  color: #000000;
}
</style>
