<script setup>
// Priority triangle: each point is a weight set (summer shade, winter sun, runoff) that sums to 1.
// Dots = precomputed optimised layouts (exact scores); click anywhere else = live re-optimisation (estimate).
import { computed, ref } from 'vue'
import { state, runLive, runArea, LIVE, AREA } from '../store.js'

const V = { s: [120, 18], w: [16, 186], r: [224, 186] } // summer top, winter bottom-left, runoff bottom-right
const xy = ([s, w, r]) => [s * V.s[0] + w * V.w[0] + r * V.r[0], s * V.s[1] + w * V.w[1] + r * V.r[1]]
const svg = ref(null)

// a ring of three sectors around each dot, one per weight, as thesis fig 5.10 (user, 16 Dec): summer on top (ochre),
// winter lower-left (grey), runoff lower-right (blue); the stronger the weight, the stronger the colour
const R1 = 8, R2 = 16.5, RT = 12.3   // smaller, more space between dots (user, 16 Dec)
const SECT = [['summer', -90, '#8C6A24'], ['winter', 150, '#665E4F'], ['runoff', 30, '#283F66']]
const pol = (x, y, r, a) => [x + r * Math.cos(a * Math.PI / 180), y + r * Math.sin(a * Math.PI / 180)]
function sector(x, y, mid) {
  const [a, b] = [mid - 60, mid + 60]
  const [p1, p2, p3, p4] = [pol(x, y, R2, a), pol(x, y, R2, b), pol(x, y, R1, b), pol(x, y, R1, a)]
  return `M${p1}A${R2},${R2} 0 0 1 ${p2}L${p3}A${R1},${R1} 0 0 0 ${p4}Z`
}
// light grey links between neighbouring dots (weights 0.25 apart on two axes), drawn behind the rings
const links = computed(() => {
  const P = points.value, out = []
  for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) {
    const d = P[i].w.map((v, k) => Math.abs(v - P[j].w[k]))
    if (Math.max(...d) < 0.26 && d.filter((v) => v > 0.01).length === 2) out.push([P[i].p, P[j].p])
  }
  return out
})
// corner labels, small and curved along the corner ring (user sketch, 16 Dec)
const uid = 'tri' + Math.random().toString(36).slice(2, 7)
const LR = R2 + 2.5, LB = R2 + 8
const arc = ([x, y], r, a, b, sweep) => `M${pol(x, y, r, a)}A${r},${r} 0 0 ${sweep} ${pol(x, y, r, b)}`
const LABELS = [['summer shade', arc(V.s, LR, -175, -5, 1)], ['winter sun', arc(V.w, LB, 215, 85, 0)], ['runoff', arc(V.r, LB, 95, -35, 0)]]
const tint = (c, w) => `color-mix(in srgb, ${c} ${Math.round((0.12 + 0.55 * w) * 100)}%, var(--bg))`

const points = computed(() =>
  (state.meta?.scenarios ?? [])
    .filter((s) => s.weights && s.in_layouts)
    .map((s) => ({ id: s.id, w: s.weights, p: xy(s.weights), pareto: s.pareto })),
)
// the selected dot: the layout on screen, or the weights a project area was optimised with
const isOn = (pt) => state.scenarioId === pt.id || (state.scenarioId === AREA && state.area?.weights?.every((v, k) => Math.abs(v - pt.w[k]) < 1e-6))
// the live estimate (or the project area's weights when they match no dot) as a triangle marker
const liveW = computed(() => (state.scenarioId === AREA && state.area?.weights ? (points.value.some(isOn) ? null : state.area.weights) : state.live?.weights))
const live = computed(() => (liveW.value ? xy(liveW.value) : null))

function weightsAt(evt) {
  const pt = svg.value.createSVGPoint()
  Object.assign(pt, { x: evt.clientX, y: evt.clientY })
  const { x, y } = pt.matrixTransform(svg.value.getScreenCTM().inverse())
  const [S, W, R] = [V.s, V.w, V.r]
  const det = (W[1] - R[1]) * (S[0] - R[0]) + (R[0] - W[0]) * (S[1] - R[1])
  let s = ((W[1] - R[1]) * (x - R[0]) + (R[0] - W[0]) * (y - R[1])) / det
  let w = ((R[1] - S[1]) * (x - R[0]) + (S[0] - R[0]) * (y - R[1])) / det
  let r = 1 - s - w
  ;[s, w, r] = [s, w, r].map((v) => Math.max(0, v))
  const n = s + w + r
  const q = [s / n, w / n].map((v) => Math.round(v * 20) / 20) // 0.05 steps
  return [q[0], q[1], Math.max(0, +(1 - q[0] - q[1]).toFixed(2))]
}
</script>

<template>
  <svg ref="svg" viewBox="-14 -18 268 238" class="tri" role="img"
       aria-label="Priority triangle: pick the weights of summer shade, winter sun and runoff"
       @click="runLive(weightsAt($event))">
    <polygon :points="[V.s, V.w, V.r].map((p) => p.join(',')).join(' ')" class="edge" />
    <path v-for="([t, d], i) in LABELS" :id="`${uid}${i}`" :key="t" :d="d" fill="none" />
    <text v-for="([t], i) in LABELS" :key="t" class="corner"><textPath :href="`#${uid}${i}`" startOffset="50%" text-anchor="middle">{{ t }}</textPath></text>
    <line v-for="([a, b], i) in links" :key="'l' + i" :x1="a[0]" :y1="a[1]" :x2="b[0]" :y2="b[1]" class="link" />
    <g v-for="pt in points" :key="pt.id" class="pt" @click.stop="state.area ? runArea(pt.w) : (state.scenarioId = pt.id)">
      <title>summer {{ pt.w[0] }} - winter {{ pt.w[1] }} - runoff {{ pt.w[2] }} (exact)</title>
      <circle :cx="pt.p[0]" :cy="pt.p[1]" :r="R1" class="hit" />
      <path v-for="([k, mid, c], i) in SECT" :key="k" :d="sector(pt.p[0], pt.p[1], mid)" class="sec" :style="{ fill: tint(c, pt.w[i]) }" />
      <circle v-if="isOn(pt)" :cx="pt.p[0]" :cy="pt.p[1]" :r="R2" class="ring-on" />
      <circle :cx="pt.p[0]" :cy="pt.p[1]" :r="R1" class="gap" />
      <circle :cx="pt.p[0]" :cy="pt.p[1]" :r="isOn(pt) ? 5.5 : 4.8" class="dot" :class="{ on: isOn(pt) }" />
      <g class="wt" :class="{ on: isOn(pt) }">
        <text v-for="([k, mid], i) in SECT" :key="k" :x="pol(pt.p[0], pt.p[1], RT, mid)[0]" :y="pol(pt.p[0], pt.p[1], RT, mid)[1]"
              text-anchor="middle" dominant-baseline="central">{{ pt.w[i] }}</text>
      </g>
    </g>
    <g v-if="live" class="live" @click.stop="state.scenarioId = state.area ? AREA : LIVE">
      <title>live estimate: summer {{ liveW[0] }} - winter {{ liveW[1] }} - runoff {{ liveW[2] }}</title>
      <polygon :points="`${live[0]},${live[1] - 8} ${live[0] - 7},${live[1] + 5} ${live[0] + 7},${live[1] + 5}`"
               :class="{ on: state.scenarioId === LIVE || state.scenarioId === AREA }" />
    </g>
  </svg>
</template>

<style scoped>
text { user-select: none; }
.tri { width: 100%; display: block; cursor: crosshair; }
.edge { fill: var(--hover); fill-opacity: 0.4; stroke: var(--muted); stroke-width: 1; }
text { font-size: 11px; fill: var(--muted); pointer-events: none; }
.corner { font-size: 7.5px; letter-spacing: 0.2px; }
.pt { cursor: pointer; }
.hit { fill: transparent; }
.sec, .ring-on, .gap, .wt { pointer-events: none; }   /* only the dot picks a layout: a click on the ring or between dots = in-between weights (user, 16 Dec) */
.sec { stroke: var(--bg); stroke-width: 1.2; }
.gap { fill: var(--bg); }
.dot { fill: var(--accent); fill-opacity: 0.55; }
.dot.on { fill-opacity: 1; }
.ring-on { fill: none; stroke: var(--text); stroke-width: 1.6; }
.pt:hover .dot { fill-opacity: 0.85; }
.link { stroke: var(--muted); stroke-opacity: 0.3; stroke-width: 1; }
.wt text { font-size: 5.2px; fill: var(--text); }
.wt.on text { font-weight: 700; }
.live polygon { fill: var(--warn); fill-opacity: 0.6; stroke: var(--warn); stroke-width: 1; cursor: pointer; }
.live polygon.on { fill-opacity: 1; stroke: var(--text); stroke-width: 1.5; }
</style>
