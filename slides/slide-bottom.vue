<script setup lang="ts">
// Slide number in the lower-right corner, so questions can name a slide.
</script>

<template>
  <div v-if="$page > 1" class="pd-page">{{ $page }}</div>
</template>

<style scoped>
.pd-page {
  position: absolute;
  right: 24px;
  bottom: 14px;
  font-size: 14px;
  color: #333333;
}
</style>
