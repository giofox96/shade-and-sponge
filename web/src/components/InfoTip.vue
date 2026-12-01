<script setup>
// An "i" that opens a short explanation on click (user tests 27 Nov: long texts hidden until asked for; "?" is the tour).
// The box is drawn on the page itself, not inside the card (user 1 Dec: it was cut off by the card and made it scroll),
// placed under the "i" and kept inside the window.
import { onBeforeUnmount, ref } from 'vue'
defineProps({ label: { type: String, default: 'More information' } })
const open = ref(false)
const btn = ref(null)
const pos = ref({})
const W = 280
function place() {
  const r = btn.value?.getBoundingClientRect()
  if (!r) return
  const left = Math.max(8, Math.min(r.left, window.innerWidth - W - 8))
  const below = r.bottom + 6
  pos.value = below > window.innerHeight - 120 ? { left: left + 'px', bottom: window.innerHeight - r.top + 6 + 'px' } : { left: left + 'px', top: below + 'px' }
}
function close() { open.value = false; off() }
function off() {
  window.removeEventListener('scroll', close, true)
  window.removeEventListener('resize', close)
  document.removeEventListener('click', close)
}
function toggle() {
  open.value = !open.value
  if (!open.value) return off()
  place()
  window.addEventListener('scroll', close, true)
  window.addEventListener('resize', close)
  document.addEventListener('click', close)
}
onBeforeUnmount(off)
</script>

<template>
  <span class="info">
    <button ref="btn" class="i" :aria-expanded="open" :aria-label="label" @click.stop="toggle">i</button>
    <Teleport to="body">
      <Transition name="pop"><span v-if="open" class="infobox" :style="pos" role="note" @click.stop><slot /></span></Transition>
    </Teleport>
  </span>
</template>

<style scoped>
.info { position: relative; display: inline-block; vertical-align: middle; margin-left: 6px; }
.i { width: 22px; height: 22px; padding: 0; border-radius: 50%; font: italic 600 13px/1 Georgia, serif; color: var(--accent); border-color: var(--accent); }
.infobox { position: fixed; z-index: 1000; width: 280px; max-width: calc(100vw - 16px); background: var(--panel); color: var(--text); border: 0.5px solid var(--line);
  border-radius: 12px; padding: 10px 12px; font-size: 13px; font-weight: 400; line-height: 1.45; letter-spacing: 0; box-shadow: 0 8px 24px rgba(42, 38, 34, 0.18); }
.pop-enter-active, .pop-leave-active { transition: opacity 0.2s, transform 0.2s; }
.pop-enter-from, .pop-leave-to { opacity: 0; transform: translateY(-4px); }
</style>
