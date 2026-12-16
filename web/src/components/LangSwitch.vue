<script setup>
// Language switch with flags (user, 16 Dec): in the header and on the guided welcome screen.
// Flags are inline SVG (emoji flags do not render on Windows). Spain without the coat of arms.
import { lang, setLang } from '../i18n.js'
const L = [['en', 'English'], ['es', 'Español'], ['ca', 'Català']]
defineProps({ big: Boolean })
</script>

<template>
  <span class="seg lang" :class="{ big }" role="group" aria-label="Language" data-noi18n>
    <button v-for="[l, name] in L" :key="l" :class="{ on: lang === l }" :aria-pressed="lang === l" :title="name" @click="setLang(l)">
      <svg viewBox="0 0 30 20" aria-hidden="true">
        <template v-if="l === 'en'">
          <clipPath id="ukc"><rect width="30" height="20" /></clipPath>
          <g clip-path="url(#ukc)">
            <rect width="30" height="20" fill="#012169" />
            <path d="M0 0L30 20M30 0L0 20" stroke="#fff" stroke-width="4" />
            <path d="M0 0L30 20M30 0L0 20" stroke="#C8102E" stroke-width="1.6" />
            <path d="M15 0V20M0 10H30" stroke="#fff" stroke-width="6" />
            <path d="M15 0V20M0 10H30" stroke="#C8102E" stroke-width="3.4" />
          </g>
        </template>
        <template v-else-if="l === 'es'">
          <rect width="30" height="20" fill="#AA151B" /><rect y="5" width="30" height="10" fill="#F1BF00" />
        </template>
        <template v-else>
          <rect width="30" height="20" fill="#FCDD09" />
          <rect v-for="i in 4" :key="i" :y="(2 * i - 1) * 20 / 9" width="30" :height="20 / 9" fill="#DA121A" />
        </template>
      </svg>
      <span>{{ big ? name : l.toUpperCase() }}</span>
    </button>
  </span>
</template>

<style scoped>
.lang button { display: inline-flex; align-items: center; gap: 6px; }
.lang svg { width: 18px; height: 12px; border-radius: 2px; box-shadow: 0 0 0 1px rgba(0, 0, 0, .15); flex: none; }
.lang.big button { padding: 8px 14px; font-size: 15px; }
.lang.big svg { width: 24px; height: 16px; }
</style>
