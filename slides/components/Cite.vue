<script setup lang="ts">
// Source line in the lower-left corner (Lafferty: cite published results; 12-14 pt).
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
  right: 90px;
  bottom: 14px;
  font-size: 14px;
  line-height: 1.3;
  color: #000000;
}
</style>
