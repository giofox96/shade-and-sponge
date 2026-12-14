<script setup>
import { onMounted, watch, ref } from 'vue'
import { download } from './exporter.js'
import { lang, setLang } from './i18n.js'
import { state, load, scenario, label, layoutEff, runLive, runArea, setAddMode, addedCsv, startDrawing, finishArea,
  cancelDrawing, clearArea, configJson, fillableSpots, spotClass, startEditArea, finishEditArea, cancelEditArea, setAreaAll, fillAreaSpots, panels, ui, MIN_SPACING_M, BALANCED, LIVE, AREA } from './store.js'
import MapView from './components/MapView.vue'
import PriorityTriangle from './components/PriorityTriangle.vue'
import TradeoffChart from './components/TradeoffChart.vue'
import CobenefitsPanel from './components/CobenefitsPanel.vue'
import KpiPanel from './components/KpiPanel.vue'
import TreeInspector from './components/TreeInspector.vue'
import ComparePanel from './components/ComparePanel.vue'
import CoverCounter from './components/CoverCounter.vue'
import PanelHandle from './components/PanelHandle.vue'
import BarriPicker from './components/BarriPicker.vue'
import SpeciesCards from './components/SpeciesCards.vue'
import Icon from './components/Icon.vue'
import MapToolbar from './components/MapToolbar.vue'
import ScheduleTable from './components/ScheduleTable.vue'
import GuidedFlow from './components/GuidedFlow.vue'
import RulesPanel from './components/RulesPanel.vue'
import ReportView from './components/ReportView.vue'

onMounted(() => load())

function downloadAdded() {
  const a = Object.assign(document.createElement('a'), { download: `added_trees_${state.site}.csv`,
    href: URL.createObjectURL(new Blob([addedCsv()], { type: 'text/csv' })) })
  a.click()
  URL.revokeObjectURL(a.href)
}
const exporting = ref(false)
const exportMsg = ref('')
async function exportAs(fmt) {
  exporting.value = true
  try {
    const n = await download(fmt)
    exportMsg.value = `Exported ${n.trees} trees, ${n.spots} free spots, ${n.buildings} buildings.`
  } catch (e) {
    exportMsg.value = `Export failed: ${e.message}`
  }
  exporting.value = false
}
function saveCfg() {
  const a = Object.assign(document.createElement('a'), { download: `shade_sponge_${state.site}_config.json`,
    href: URL.createObjectURL(new Blob([configJson()], { type: 'application/json' })) })
  a.click()
  URL.revokeObjectURL(a.href)
}
function clearAdded() {
  state.added = []
  state.selected = null
  state.addedVersion++
}

watch(() => state.area, (A) => { if (!A && state.view === 'report') state.view = 'map' }) // the report needs an area

// Constraints changed: re-optimise live with the weights on screen (live or a precomputed optimised layout)
watch(
  () => [state.share, state.exclude.length, state.minEff],
  () => {
    if (state.loadingConfig) return // a loaded configuration runs its own optimisation
    const w = scenario.value?.weights
    if (w) state.scenarioId === AREA ? runArea(w) : runLive(w)
  },
)
</script>

<template>
  <div v-if="state.error" class="msg">{{ state.error }}</div>
  <div v-else-if="!state.meta" class="msg">Loading site…</div>
  <div v-else class="app" :class="ui.mode" :style="{ '--lw': panels.leftOpen && ui.mode === 'expert' ? panels.leftW + 'px' : '0px', '--rw': panels.rightOpen && ui.mode === 'expert' ? panels.rightW + 'px' : '0px' }">
    <header>
      <b>Shade and sponge</b>
      <span class="muted">{{ state.meta.site.name }}, Barcelona</span>
      <span v-if="state.meta.site.validated === false" class="notval" title="The method is validated in Porta only: here it is applied with the same model and the barri's own data">applied, not validated</span>
      <span class="spacer"></span>
      <span class="seg" role="group" aria-label="Mode">
        <button :class="{ on: ui.mode === 'guided' }" :aria-pressed="ui.mode === 'guided'" title="One step at a time (v0.2.0)" @click="ui.mode = 'guided'">Guided</button>
        <button :class="{ on: ui.mode === 'expert' }" :aria-pressed="ui.mode === 'expert'" title="Every setting at once (as v0.1.0)" @click="ui.mode = 'expert'">Expert</button>
      </span>
      <span class="seg" role="group" aria-label="Language" data-noi18n>
        <button v-for="l in ['en', 'es', 'ca']" :key="l" :class="{ on: lang === l }" :aria-pressed="lang === l"
                :title="{ en: 'English', es: 'Español', ca: 'Català' }[l]" @click="setLang(l)">{{ l.toUpperCase() }}</button>
      </span>
      <span class="seg" role="group" aria-label="Colour theme">
        <button v-for="[t, l] in [['auto', 'Auto'], ['light', 'Light'], ['dark', 'Dark']]" :key="t" :class="{ on: ui.theme === t }"
                :aria-pressed="ui.theme === t" :title="t === 'auto' ? 'Follow the system setting' : `${l} theme`" @click="ui.theme = t">{{ l }}</button>
      </span>
    </header>

    <aside v-show="panels.leftOpen && ui.mode === 'expert'" class="left">
      <template v-if="ui.mode === 'expert'">
      <!-- the guided flow's steps, all open at once (user 10 Dec): Where, Today, Replace, Add, Priorities (right), Result (right), Compare, Report and save -->
      <section class="step">
        <h3><i>1</i>Where <span class="muted">{{ state.barri }}</span></h3>
        <p class="lead">The neighbourhood, then the street you are redesigning.</p>
        <details class="sub-group" open><summary>Neighbourhood</summary><BarriPicker /></details>
        <p class="sub">Project area <span class="muted">{{ state.area ? `${state.area.all ? state.area.idx.length + state.area.keptIdx.length + ' trees' : state.area.idx.length + ' planes'}` : 'whole site' }}</span></p>
        <div class="btns">
          <button v-if="!state.drawing && !state.editing" @click="startDrawing">{{ state.area ? 'Redraw' : 'Draw an area' }}</button>
          <button v-if="state.area && !state.drawing" class="ico" :class="{ on: state.editing }" :aria-pressed="state.editing"
                  title="Move, add or remove the corners of the area" @click="state.editing ? finishEditArea() : startEditArea()">
            <Icon name="edit" />{{ state.editing ? 'Done' : 'Edit area' }}</button>
          <button v-if="state.editing" @click="cancelEditArea">Cancel</button>
          <button v-if="state.drawing" :disabled="state.draft.length < 3" @click="finishArea">Finish ({{ state.draft.length }} corners)</button>
          <button v-if="state.drawing" @click="cancelDrawing">Cancel</button>
          <button v-if="state.area && !state.drawing && !state.editing" @click="clearArea">Whole site</button>
        </div>
        <details class="how"><summary>How it works</summary>
          <p class="small muted">Trees are replaced where a dead tree, a project or a street rebuild opens the ground. Draw that place: only the
            trees inside are replaced and compared, today's trees stay everywhere else. Free spots are sidewalks of at least 2.5 m with room
            for a tree by the city's spacing rule (Plec 2024), away from the crossings, traffic signals, parking entrances and bus stops mapped in OpenStreetMap (still an upper bound: driveways, lamps and services are not in the data); each gets
            its sidewalk's size class.</p>
        </details>
      </section>

      <section class="step">
        <h3><i>2</i>Today</h3>
        <p class="lead">What grows there now: the starting point of every comparison.</p>
        <div class="btns">
          <button :class="{ on: state.scenarioId === 'S0_current' }" @click="state.scenarioId = 'S0_current'">Show today's trees</button>
          <button :class="{ on: state.showSchedule }" :aria-pressed="state.showSchedule" @click="state.showSchedule = !state.showSchedule">Tree table</button>
        </div>
      </section>

      <section class="step">
        <h3><i>3</i>Replace</h3>
        <p class="lead">Which trees change. Mark single trees Keep, Move or Replace in the tree table.</p>
        <template v-if="state.area && !state.drawing && !state.editing">
          <div class="btns">
            <button class="ico" :class="{ on: state.area.all }" :aria-pressed="state.area.all" :disabled="!state.area.idx.length"
                    :title="`Replace all ${state.area.idx.length + state.area.keptIdx.length} trees, not only the ${state.area.idx.length} planes`"
                    @click="setAreaAll(!state.area.all)">
              <Icon name="swap" />Replace all {{ state.area.idx.length + state.area.keptIdx.length }}</button>
          </div>
          <p class="small muted">{{ state.area.all ? 'All the street trees inside are replaced.' : `Only the ${state.area.idx.length} planes are replaced.` }}</p>
          <p v-if="state.area.all" class="small accent">New trees are scored at the selected size, today's at theirs: replacing young or healthy
            trees looks like a gain that takes years to arrive.</p>
        </template>
        <p v-else class="small muted">Draw a project area first (step 1): only the planes inside it are replaced.</p>
      </section>

      <section class="step">
        <h3><i>4</i>Add <span class="muted">{{ state.added.length ? `${state.added.length} added` : '' }}</span></h3>
        <p class="lead">New trees on the free spots, or anywhere you click.</p>
        <template v-if="state.area && !state.drawing && !state.editing">
          <div class="btns">
            <button class="ico" :disabled="!fillableSpots().length" title="Plant a tree on every free spot inside the area"
                    @click="fillAreaSpots"><Icon name="fill" />Fill {{ fillableSpots().length }} spots</button>
          </div>
          <label v-if="state.area.spotIdx.some((s) => spotClass(s) === 'conditional')" class="check small"
                 title="Conditional spots (amber dot) need a sign, crossing, lamp, bollard or bus stop moved: check on site">
            <input type="checkbox" v-model="state.useConditional" />
            Include {{ state.area.spotIdx.filter((s) => spotClass(s) === 'conditional').length }} conditional spots</label>
        </template>
        <div class="btns">
          <button class="ico" :class="{ on: state.addMode }" :aria-pressed="state.addMode" :disabled="state.drawing || state.editing"
                  :title="state.area ? 'Click inside the project area to add trees' : 'Click on the map to add trees'"
                  @click="setAddMode(!state.addMode)"><Icon name="add" />{{ state.addMode ? 'Stop adding' : 'Add trees' }}</button>
          <button v-if="state.added.length" @click="downloadAdded">Download CSV</button>
          <button v-if="state.added.length" @click="clearAdded">Clear</button>
        </div>
        <p v-if="state.addMode" class="small muted">The map shades where a tree can go: green = open ground, amber = allowed with a
          warning (under 2 m from a building or {{ MIN_SPACING_M }} m from a tree). Click there or on a green free spot. Each tree gets the best species for the current
          priorities (change it in the inspector). The {{ MIN_SPACING_M }} m spacing is an assumption.</p>
        <p v-if="state.addMsg" class="small accent">{{ state.addMsg }}</p>
      </section>

      <section class="step">
        <h3><i>5</i>Priorities <span class="muted">result on the right (5, 6)</span></h3>
        <p class="lead">What matters most: summer shade, winter sun, less water to the flood spots. Pick on the triangle; the rules below bound every layout.</p>
      </section>
      <details class="group">
        <summary>Rules and species <span class="muted">{{ Math.round(state.share * 100) }}% cap{{ state.minEff ? `, ≥ ${state.minEff.toFixed(1)} species` : '' }}{{ state.exclude.length ? ` - ${state.exclude.length} excluded` : '' }}</span></summary>
        <RulesPanel />
      </details>


      <section class="step">
        <h3><i>7</i>Compare</h3>
        <p class="lead">Show another layout on the map, or put them side by side.</p>
        <div class="btns">
          <button :class="{ on: state.scenarioId === 'S0_current' }" @click="state.scenarioId = 'S0_current'">Today</button>
          <button :class="{ on: state.scenarioId === 'S1b_obs_0' }" @click="state.scenarioId = 'S1b_obs_0'">City practice</button>
          <button :class="{ on: state.scenarioId.startsWith('S4') || state.scenarioId === LIVE }" @click="state.scenarioId = BALANCED">Optimised</button>
          <button v-if="state.area" :class="{ on: state.scenarioId === AREA }" @click="state.scenarioId = AREA">Project area</button>
          <button class="ghost" :class="{ on: state.scenarioId === 'S1_random_0' }" title="A random palette under the same rules: what optimisation adds over chance"
                  @click="state.scenarioId = 'S1_random_0'">Random</button>
        </div>
        <div class="btns"><button :class="{ on: state.view === 'compare' }" @click="state.view = state.view === 'compare' ? 'map' : 'compare'">Side by side</button></div>
      </section>

      <section class="step">
        <h3><i>8</i>Report and save <span class="muted">{{ state.area ? 'project area' : 'whole site' }}</span></h3>
        <p class="lead">A one-page report, the project file, and the layout for CAD or GIS.</p>
        <div class="btns">
          <button :disabled="!state.area" :title="state.area ? 'One-page report of the project area' : 'Draw a project area first'"
                  :class="{ on: state.view === 'report' }" @click="state.view = state.view === 'report' ? 'map' : 'report'">Report</button>
          <button @click="saveCfg">Save project</button>
        </div>
        <div class="btns">
          <button :disabled="exporting" title="AutoCAD R12 DXF: crowns, labels, free spots, buildings extruded to their height"
                  @click="exportAs('dxf')">CAD (DXF)</button>
          <button :disabled="exporting" title="GeoPackage for QGIS or ArcGIS: trees, free spots, buildings, sidewalk edges"
                  @click="exportAs('gpkg')">GIS (GeoPackage)</button>
        </div>
        <p class="small muted">The layout on screen, in EPSG:25831 metres: trees (existing, replacement, added), free spots, and buildings and
          sidewalk edges within 20 m.{{ exportMsg ? ' ' + exportMsg : '' }}</p>
      </section>

      <details class="group">
        <summary>Data and sources</summary>
        <p class="small muted sources">
          Street trees and neighbourhood outlines: Ajuntament de Barcelona, Open Data BCN (CC BY 4.0);
          LiDAR crowns, terrain, building heights: ICGC 2021–2022 (CC BY 4.0);
          Sidewalks and building footprints: 1:1000 base map, Ajuntament de Barcelona (CC BY 4.0);
          Basemap: © OpenStreetMap contributors (ODbL); tiles OpenFreeMap (light) and © CARTO (dark);
          Aerial photo: orthophoto of Catalonia, ICGC (CC BY 4.0);
          Flood-hazard index: Barcelona Resilience Atlas, Barcelona Regional (derived threshold; licence not stated);
          Design storms: PDISBA rainfall study; Storm months: Esbrí, Rigo and Llasat;
          Interception calibration: Anys and Weiler 2024 data (CC BY-NC 4.0).
          Thesis prototype (MaCAD, IAAC); heat is a shade proxy, not UTCI.
          <a href="https://github.com/giofox96/shade-and-sponge" target="_blank" rel="noopener">Code and method</a>
        </p>
      </details>
      </template>
    </aside>

    <main>
      <div v-if="ui.mode === 'expert'" class="tabs seg" role="tablist" aria-label="View">
        <button v-for="[v, l] in [['map', 'Map'], ['compare', 'Compare side by side'], ['species', 'Species'], ...(state.area ? [['report', 'Report']] : [])]" :key="v" role="tab"
                :aria-selected="state.view === v" :class="{ on: state.view === v }" @click="state.view = v">{{ l }}</button>
        <button :class="{ on: state.showSchedule }" :aria-pressed="state.showSchedule"
                title="Tree schedule: every tree and free spot as a table linked to the map, with Action, Reason and Field check"
                @click="state.showSchedule = !state.showSchedule">Schedule</button>
      </div>
      <ReportView v-if="state.view === 'report'" />
      <ComparePanel v-else-if="state.view === 'compare'" />
      <SpeciesCards v-else-if="state.view === 'species'" />
      <template v-else><MapView :key="state.site" /><MapToolbar /></template>
      <Transition name="sheet"><ScheduleTable v-if="state.showSchedule" /></Transition>
      <GuidedFlow v-if="ui.mode === 'guided'" />
      <Transition name="sheet">
        <aside v-if="ui.mode === 'guided' && state.selected != null && state.view === 'map'" class="inspect-card" aria-label="Selected tree">
          <button class="close" aria-label="Close" @click="state.selected = null">×</button>
          <TreeInspector />
        </aside>
      </Transition>
      <PanelHandle v-if="ui.mode === 'expert'" side="left" />
      <PanelHandle v-if="ui.mode === 'expert'" side="right" />
    </main>

    <aside v-show="panels.rightOpen && ui.mode === 'expert'" class="right">
      <!-- priorities and the trade-off chart together: the triangle steers the optimiser, the chart shows where the result lands -->
      <section class="step">
        <h3><i>5</i>Priorities</h3>
        <p class="sub">Click a point to re-optimise</p>
        <PriorityTriangle />
        <p v-if="state.busy" class="small accent">Optimising…</p>
        <p v-if="state.liveError" class="small danger">{{ state.liveError }}</p>
        <details class="how"><summary>How it works</summary>
          <p class="small muted">Dots are precomputed layouts with exact scores (filled blue = on the trade-off front). A click anywhere else re-optimises
            in your browser: the result is an estimate. The same applies inside a project area.</p>
        </details>
        <p class="sub">Summer shade vs winter shade</p>
        <TradeoffChart />
      </section>
      <section class="step">
        <h3><i>6</i>Result</h3>
        <p class="small muted scen">{{ label(scenario) }}</p>
        <KpiPanel />
        <p class="sub">Canopy cover</p><CoverCounter />
      </section>
      <section><h3>Co-benefits <span class="muted">indicators, not optimised</span></h3><CobenefitsPanel /></section>
      <section><h3>Selected tree</h3><TreeInspector /></section>
    </aside>
  </div>
</template>
