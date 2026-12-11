<script setup lang="ts">
// Source line above the footer bar (Lafferty: cite published results; 12-14 pt).
</script>

<template>
  <div class="deck-cite">
    <slot />
  </div>
</template>

<style scoped>
.deck-cite {
  position: absolute;
  left: 56px;
  right: 56px;
  bottom: 34px;
  font-size: 14px;
  line-height: 1.25;
  color: #000000;
}
</style>
