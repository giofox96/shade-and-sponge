<script setup>
// An icon of the slides (Lucide line icons, 2 px stroke) in one of the slides' colours (user 1 Dec)
import ICONS from '../assets/lucide.js'
defineProps({ name: { type: String, required: true }, color: { type: String, default: 'currentColor' }, size: { type: Number, default: 22 } })
</script>

<template>
  <!-- eslint-disable-next-line vue/no-v-html: fixed markup from assets/lucide.js, no user input -->
  <svg class="sicon" viewBox="0 0 24 24" :width="size" :height="size" aria-hidden="true" fill="none" :stroke="color" stroke-width="2"
       stroke-linecap="round" stroke-linejoin="round" v-html="ICONS[name]" />
</template>

<style scoped>
.sicon { flex: none; vertical-align: -0.2em; }
</style>
