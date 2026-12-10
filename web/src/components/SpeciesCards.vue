<script setup>
// Species cards: one botanical card per palette species, with a freely licensed photo (web/public/species/, from
// scripts/fetch_species_photos.py) and a dashboard of the traits the tool uses (meta.json → palette). The profile
// drawing is to one scale on every card, with a 1.7 m person, so the species compare at a glance.
import { computed, ref } from 'vue'
import { state } from '../store.js'
import { summary, scopeIsArea } from '../speciesview.js'
import SpeciesStats from './SpeciesStats.vue'
import SpeciesCard from './SpeciesCard.vue'

const photos = ref({})
fetch('./species/photos.json').then((r) => (r.ok ? r.json() : {})).then((j) => (photos.value = j)).catch(() => {})

const sort = ref('palette')
const maxH = computed(() => Math.max(...state.meta.palette.map((p) => p.height_m)))
const maxLai = computed(() => Math.max(...state.meta.palette.map((p) => p.lai)))
const cards = computed(() => {
  const c = state.meta.palette.map((p, j) => ({ ...p, j, n: summary.value.counts.get(j) ?? 0, photo: photos.value[p.species] }))
  const key = { height: 'height_m', crown: 'crown_diam_m', lai: 'lai', used: 'n' }[sort.value]
  return key ? c.sort((a, b) => b[key] - a[key]) : c
})
// profile drawing: metres → px at one scale for all cards (120 × 100 viewBox, SpeciesCard.vue)
const S = computed(() => 84 / Math.max(maxH.value, 10))
</script>

<template>
  <div class="cards-view">
    <div class="bar">
      <div>
        <h2>Species <span class="muted">{{ scopeIsArea ? 'project area' : 'whole neighbourhood' }}</span></h2>
        <p class="small muted">The street trees of the layout on screen, then the {{ state.meta.palette.length }} species of this palette with
          the traits the tool uses: medians of the Porta trees measured by LiDAR (ICGC 2021). Same drawing scale on every card.</p>
      </div>
      <span v-if="state.area" class="seg" role="group" aria-label="Trees counted">
        <button :class="{ on: !scopeIsArea }" @click="state.speciesScope = 'site'">Whole neighbourhood</button>
        <button :class="{ on: scopeIsArea }" @click="state.speciesScope = 'area'">Project area</button>
      </span>
      <label class="small muted">Sort
        <select v-model="sort" aria-label="Sort species">
          <option value="palette">Palette order</option>
          <option value="used">Trees in view</option>
          <option value="height">Height</option>
          <option value="crown">Crown width</option>
          <option value="lai">LAI</option>
        </select>
      </label>
    </div>
    <SpeciesStats />
    <div class="grid">
      <SpeciesCard v-for="p in cards" :key="p.species + p.j" :p="p" :s="S" :max-lai="maxLai"
                   :n-label="scopeIsArea ? 'in the area' : 'in view'" />
    </div>
    <p class="small muted foot">Height, crown width, clear trunk (crown base) and LAI: medians of the LiDAR-measured Porta trees of the
      trunk class shown (the thesis compares species at equal trunk size); the LAI is a LiDAR proxy, not a measured value. Trunk
      classes: Barcelona street-tree guide 2011; sidewalk size classes: Parcs i Jardins Plec 2024. Photos: Wikimedia Commons, each under the licence shown.</p>
  </div>
</template>

<style scoped>
.cards-view { height: 100%; overflow: auto; padding: 54px 16px 16px; box-sizing: border-box; background: var(--bg); }
.bar { display: flex; justify-content: space-between; align-items: flex-end; gap: 12px; margin-bottom: 12px; flex-wrap: wrap; }
.bar h2 { font-size: 16px; font-weight: 500; margin: 0; }
.bar h2 .muted { font-size: 12px; font-weight: 400; margin-left: 6px; }
.bar p { max-width: 60ch; }
.bar label { display: flex; align-items: center; gap: 6px; }
.bar select { width: auto; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 14px; }
.foot { margin-top: 14px; max-width: 90ch; }
.small { font-size: 11px; line-height: 1.45; }
.muted { color: var(--muted); }
</style>
