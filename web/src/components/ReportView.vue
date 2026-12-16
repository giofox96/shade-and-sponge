<script setup>
// One-page report of the project area (v0.2.0; redone after the 27 Nov user tests: charts, maps, and a PDF of the page
// only). Scripted sentences from the numbers on screen, no LLM. "Print or save as PDF" opens the page alone in a new window.
import { computed, ref, reactive, watch, onMounted, onBeforeUnmount } from 'vue'
import { state, areaCover, layoutEff, label, scenario, projectCost, currentLayout, keptReplaced, costs, dataUrl } from '../store.js'
import { collect } from '../exporter.js'
import { makeToXY } from '../pointpot.js'
import { summary, scopeIsArea } from '../speciesview.js'
import Icon from './Icon.vue'
import ArcGauge from './ArcGauge.vue'
import SlideIcon from './SlideIcon.vue'
import PriorityTriangle from './PriorityTriangle.vue'
import TradeoffChart from './TradeoffChart.vue'
import SpeciesStats from './SpeciesStats.vue'
import SpeciesCard from './SpeciesCard.vue'

const A = computed(() => state.area)
const s0 = computed(() => state.meta.scenarios.find((s) => s.id === 'S0_current').metrics)
const n = (v, d = 0) => Math.abs(v).toLocaleString('en', { maximumFractionDigits: d })
const eur = (v) => Number(v).toLocaleString('en', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
const short = (v) => Math.abs(v).toLocaleString('en', Math.abs(v) >= 1000 ? { notation: 'compact', maximumFractionDigits: 1 } : { maximumFractionDigits: 1 })
const pct = (a, b) => (b ? (100 * a) / b : 0)
// change of the area against today (its own trees) and against the city's practice on the same positions
const rows = computed(() => {
  const L = A.value?.local, M = A.value?.metrics, C = A.value?.city?.metrics
  if (!L || !M) return null
  const vsCity = (k) => (C ? M[k] - C[k] : null)
  return {
    summer: { d: L.shade_summer_m2h.delta, p: pct(L.shade_summer_m2h.delta, L.shade_summer_m2h.today), c: vsCity('shade_summer_m2h') },
    winter: { d: L.shade_winter_m2h.delta, p: pct(L.shade_winter_m2h.delta, L.shade_winter_m2h.today), c: vsCity('shade_winter_m2h') },
    hot: { d: L.runoff_hot_m3.delta, c: vsCity('runoff_hot_m3') },
    rain: { d: L.interception_m3?.delta ?? 0 },
  }
})
// the versions compared (user 27 Nov: "the three versions, and dynamic": pick which ones the report shows)
// order: today, the city's mix, this project always last (user 10 Dec)
const VERSIONS = [['today', 'Today'], ['city', "City's mix"], ['tool', 'This project']]
// the slides' palette (scripts/make_infographics.py): ink, muted, heat, rain, tree, warn
const C = { ink: '#2A2622', muted: '#665E4F', heat: '#663825', rain: '#283F66', tree: '#3F663E', warn: '#8C6A24' }
const BAR_ICON = { 'Summer shade': ['sun', C.heat], 'Winter shade': ['snowflake', C.rain], 'Rain held by the crowns': ['cloud-rain', C.rain] }
const show = reactive({ today: true, tool: true, city: true })
// bars: today, the tool, the city's mix, for the trees of the area on their own
const bars = computed(() => {
  const L = A.value?.local, M = A.value?.metrics, C = A.value?.city?.metrics
  if (!L || !M) return []
  const row = (k, name, unit, good) => {
    const today = L[k].today, tool = today + L[k].delta, city = C ? today + (C[k] - s0.value[k]) : null
    const vals = [['Today', today, 'today'], ...(city != null ? [["City's mix", city, 'city']] : []), ['This project', tool, 'tool']].filter((v) => show[v[2]])
    return { name, unit, good, vals, max: Math.max(today, tool, city ?? 0, 1e-9) }
  }
  return [row('shade_summer_m2h', 'Summer shade', 'm²·h', 'more is better'), row('shade_winter_m2h', 'Winter shade', 'm²·h', 'less is better'),
    ...(L.interception_m3 ? [row('interception_m3', 'Rain held by the crowns', 'm³', 'more is better')] : [])].filter((r) => r.max > 0.01) // nothing to show
})
const trees = computed(() => (A.value ? A.value.idx.length + A.value.keptRows.length : 0))
const pal = computed(() => state.meta.palette)
const colorOf = (sp) => pal.value.find((p) => p.species === sp && p.in_palette)?.color
const mix = computed(() => {
  // the replaced positions and the added trees: both are planted by the project (user 1 Dec: an add-only area showed nothing)
  const c = { ...(A.value?.counts ?? {}) }
  void state.addedVersion
  state.added.forEach((t) => { const sp = pal.value[t.species]?.species; if (sp) c[sp] = (c[sp] ?? 0) + 1 })
  const tot = Object.values(c).reduce((a, b) => a + b, 0) || 1
  return Object.entries(c).filter(([, k]) => k > 0).sort((a, b) => b[1] - a[1])
    .map(([s, k]) => ({ s, k, w: (100 * k) / tot, color: colorOf(s) ?? '#999' }))
})
const better = computed(() => {
  const r = rows.value
  if (!r) return { up: [], down: [] }
  const up = [], down = []
  // a change smaller than these counts as unchanged (1 m²·h of shade, 1 litre, 0.05 pts of cover)
  const put = (v, eps, good, name) => Math.abs(v) >= eps && (v * good > 0 ? up : down).push(name)
  put(r.summer.d, 1, 1, 'summer shade')
  put(r.winter.d, 1, -1, 'winter sun')
  put(r.hot.d, 0.001, -1, 'water reaching the flood hotspots')
  if (areaCover.value) put(areaCover.value.now - areaCover.value.today, 0.05, 1, 'canopy cover')
  return { up, down }
})
// the comparison maps (user 1 Dec: same drawing as the big map): OpenStreetMap, area, real crowns;
// the species of the replaced positions and of the added trees change. City's mix = the most likely species at each position
// (the added spots too, store.js areaCity)
function planTrees(kind) {
  const g = geo.value
  if (!g || !A.value) return []
  if (kind !== 'city') return map.value.trees
  const repl = keptReplaced(true), cityPl = new Map(A.value.idx.map((i, k) => [i, A.value.city?.planeLayout?.[k]]))
  return g.trees.map((t) => {
    const j = t.ref?.plane != null ? cityPl.get(t.ref.plane) : t.ref?.kept != null ? repl.get(t.ref.kept) : t.ref?.added != null ? A.value.city?.addedLayout?.[t.ref.added] : null
    const s = j != null ? pal.value[j] : null
    return s?.in_palette ? { ...treeDot(t), r: Math.max(1, s.crown_diam_m / 2), c: s.color } : treeDot(t)
  })
}
const plans = computed(() => (map.value ? VERSIONS.filter(([k]) => k !== 'today' && show[k] && (k !== 'city' || A.value?.city))
  .map(([k, l]) => ({ k, l, trees: planTrees(k) })) : []))
const today = new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' })

// ---- the big map, in EPSG:25831 metres (the exporter's own records): buildings, sidewalk edges, trees, spots ----------
const geo = ref(null)
watch(() => [A.value?.version, state.addedVersion, state.scenarioId], async () => { geo.value = A.value ? await collect() : null }, { immediate: true })
const MARGIN = 25 // m around the area
const layers = reactive({ under: 'osm', trees: true })
const treeDot = (t) => ({ x: t.xy[0], y: -t.xy[1], r: Math.max(1, t.crown_diam_m / 2), c: t.status === 'existing' ? null : colorOf(t.species), ring: t.status === 'new_added' })
// OpenStreetMap under the maps (user 1 Dec: "put OSM directly under the maps", replacing our street labels): raster tiles
// of tile.openstreetmap.org, each placed on the EPSG:25831 map by the affine transform of its corners (the site's
// lon/lat -> metres mapping is affine; within a 100-200 m tile the Mercator stretch is negligible)
function osmTiles(box) {
  const f = makeToXY(state.meta.grid)
  const [x0, y0] = f(0, 0), [xa, ya] = f(1, 0), [xb, yb] = f(0, 1) // affine: xy = o + lon * a + lat * b
  const det = (xa - x0) * (yb - y0) - (xb - x0) * (ya - y0)
  const ll = (x, y) => [((x - x0) * (yb - y0) - (xb - x0) * (y - y0)) / det, ((xa - x0) * (y - y0) - (x - x0) * (ya - y0)) / det]
  const corners = [[box[0], box[1]], [box[2], box[1]], [box[0], box[3]], [box[2], box[3]]].map(([x, y]) => ll(x, y))
  const lat0 = corners.reduce((a, c) => a + c[1], 0) / 4
  // ~1,200 px across the map (ASSUMPTION: enough for print), within OSM's zoom 15-19
  const z = Math.max(15, Math.min(19, Math.round(Math.log2((156543.03 * Math.cos((lat0 * Math.PI) / 180) * 1200) / (box[2] - box[0])))))
  const N = 2 ** z
  const tx = (lon) => ((lon + 180) / 360) * N
  const ty = (lat) => { const r = (lat * Math.PI) / 180; return ((1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2) * N }
  const lon = (x) => (x / N) * 360 - 180, lat = (y) => (Math.atan(Math.sinh(Math.PI * (1 - (2 * y) / N))) * 180) / Math.PI
  const xs = corners.map((c) => tx(c[0])), ys = corners.map((c) => ty(c[1]))
  const out = []
  for (let x = Math.floor(Math.min(...xs)); x <= Math.floor(Math.max(...xs)); x++)
    for (let y = Math.floor(Math.min(...ys)); y <= Math.floor(Math.max(...ys)); y++) {
      const P = (i, j) => { const q = f(lon(x + i), lat(y + j)); return [q[0], -q[1]] } // svg y points down
      const [tl, tr, bl] = [P(0, 0), P(1, 0), P(0, 1)]
      const m = [(tr[0] - tl[0]) / 256, (tr[1] - tl[1]) / 256, (bl[0] - tl[0]) / 256, (bl[1] - tl[1]) / 256, tl[0], tl[1]]
      out.push({ href: `https://tile.openstreetmap.org/${z}/${x}/${y}.png`, m: `matrix(${m.map((v) => v.toFixed(6)).join(' ')})` })
    }
  return out
}
const map = computed(() => {
  const g = geo.value
  if (!g?.area) return null
  const xs = g.area.map((v) => v[0]), ys = g.area.map((v) => v[1])
  const box = [Math.min(...xs) - MARGIN, Math.min(...ys) - MARGIN, Math.max(...xs) + MARGIN, Math.max(...ys) + MARGIN]
  const P = (pts) => pts.map(([x, y]) => `${x.toFixed(1)},${(-y).toFixed(1)}`).join(' ')
  const inBox = ([x, y]) => x >= box[0] && x <= box[2] && y >= box[1] && y <= box[3]
  const G = state.meta.grid
  return {
    box, vb: `${box[0]} ${-box[3]} ${box[2] - box[0]} ${box[3] - box[1]}`, w: box[2] - box[0], h: box[3] - box[1],
    area: P(g.area),
    bld: g.buildings.filter((b) => b.rings[0].some(inBox)).map((b) => P(b.rings[0])),
    edges: g.edges.filter((e) => e.line.some(inBox)).map((e) => ({ d: P(e.line), kind: e.kind })),
    trees: g.trees.map(treeDot),
    osm: osmTiles(box),
    grid: { x: G.x0, y: -G.y1, w: G.W * G.res, h: G.H * G.res },
    orto: `https://geoserveis.icgc.cat/servei/catalunya/orto-territorial/wms?REQUEST=GetMap&SERVICE=WMS&VERSION=1.3.0&LAYERS=ortofoto_color_vigent&STYLES=&CRS=EPSG:25831&BBOX=${box.map((v) => v.toFixed(0)).join(',')}&WIDTH=1600&HEIGHT=${Math.round((1600 * (box[3] - box[1])) / (box[2] - box[0]))}&FORMAT=image/jpeg`,
  }
})
const UNDER = computed(() => [['osm', 'OpenStreetMap'], ['none', 'Nothing'], ['orto', 'Orthophoto'], ...(state.meta.overlays ?? []).map((o) => [o.id, o.label.replace(/ \(.*\)$/, '')])])
const underFile = computed(() => state.meta.overlays?.find((o) => o.id === layers.under)?.file)
// the comparison maps choose their own base (user 10 Dec), from the same list as the big map
const plansUnder = ref('osm')
const plansFile = computed(() => state.meta.overlays?.find((o) => o.id === plansUnder.value)?.file)
// where the area is: its centre, in degrees and in EPSG:25831 metres
const centre = computed(() => {
  if (!A.value || !geo.value?.area) return null
  const m = (a, k) => a.reduce((s, v) => s + v[k], 0) / a.length
  return { lat: m(A.value.poly, 1), lon: m(A.value.poly, 0), x: m(geo.value.area, 0), y: m(geo.value.area, 1) }
})

// ---- key maps: the city's barris with this one marked, and the barri with the area --------------------------------
const barris = ref(null)
onMounted(async () => { barris.value = await fetch('./data/barris.geojson').then((r) => r.json()).catch(() => null) })
function fit(rings, W, H, pad = 6) {
  const all = rings.flat(), kx = Math.cos((41.4 * Math.PI) / 180)
  const xs = all.map((q) => q[0] * kx), ys = all.map((q) => q[1])
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)]
  const s = Math.min((W - 2 * pad) / (x1 - x0), (H - 2 * pad) / (y1 - y0))
  const ox = (W - (x1 - x0) * s) / 2, oy = (H - (y1 - y0) * s) / 2
  const f = ([lon, lat]) => [(lon * kx - x0) * s + ox, (y1 - lat) * s + oy]
  return { f, d: (r) => 'M' + r.map((q) => f(q).map((v) => v.toFixed(1)).join(',')).join('L') + 'Z' }
}
const outer = (g) => (g.type === 'Polygon' ? [g.coordinates[0]] : g.coordinates.map((p) => p[0]))
const keys = computed(() => {
  const fc = barris.value
  if (!fc || !A.value) return null
  const me = fc.features.find((b) => b.properties.site && state.site.startsWith(b.properties.site))
  const city = fit(fc.features.flatMap((b) => outer(b.geometry)), 200, 180)
  const near = me ? fit(outer(me.geometry), 200, 180) : null
  return {
    city: fc.features.map((b) => ({ d: outer(b.geometry).map(city.d).join(''), on: b === me })), // no red dot on the city key map (user 10 Dec): the barri is highlighted
    name: me?.properties.name ?? state.meta.site.name,
    barri: near && outer(me.geometry).map(near.d).join(''), area: near && near.d(A.value.poly),
  }
})

// ---- species donut with the names around it, on leader lines (user 27 Nov) ------------------------------------------
const pie = computed(() => {
  const m = mix.value, tot = m.reduce((a, x) => a + x.k, 0)
  if (!tot) return null
  const cx = 260, cy = 120, R = 82, r = 50
  let a = -Math.PI / 2
  const at = (ang, rad) => [cx + rad * Math.cos(ang), cy + rad * Math.sin(ang)]
  const slices = m.map((x) => {
    const a0 = a, a1 = (a += (2 * Math.PI * x.k) / tot), big = a1 - a0 > Math.PI ? 1 : 0, mid = (a0 + a1) / 2
    const [p0, p1, q1, q0] = [at(a0, R), at(a1, R), at(a1, r), at(a0, r)]
    const d = m.length === 1 ? `M${cx - R},${cy}a${R},${R} 0 1,0 ${2 * R},0a${R},${R} 0 1,0 ${-2 * R},0M${cx - r},${cy}a${r},${r} 0 1,1 ${2 * r},0a${r},${r} 0 1,1 ${-2 * r},0`
      : `M${p0}A${R},${R} 0 ${big},1 ${p1}L${q1}A${r},${r} 0 ${big},0 ${q0}Z`
    return { ...x, d, mid, right: Math.cos(mid) >= 0, y: at(mid, R + 14)[1] }
  })
  // labels: each side sorted top to bottom, at least 15 units apart
  for (const right of [true, false]) {
    const side = slices.filter((s) => s.right === right).sort((p, q) => p.y - q.y)
    side.forEach((s, k) => (s.ly = Math.max(s.y, k ? side[k - 1].ly + 15 : 8)))
    const over = side.length ? side[side.length - 1].ly - 236 : 0
    if (over > 0) side.forEach((s) => (s.ly -= over))
  }
  return { cx, cy, slices: slices.map((s) => {
    const [ex, ey] = at(s.mid, R + 4), lx = cx + (s.right ? R + 34 : -R - 34)
    return { ...s, line: `M${ex.toFixed(1)},${ey.toFixed(1)}L${(cx + (s.right ? 1 : -1) * (R + 22)).toFixed(1)},${s.ly.toFixed(1)}L${lx.toFixed(1)},${s.ly.toFixed(1)}`,
      lx: lx + (s.right ? 4 : -4), anchor: s.right ? 'start' : 'end' }
  }) }
})

// ---- the species planted, with their photos and side views at one scale (user 1 Dec: "tree statistics with the images")
const photos = ref({})
onMounted(async () => {
  state.speciesScope = 'area' // the Species statistics of this report are the area's
  photos.value = await fetch('./species/photos.json').then((r) => (r.ok ? r.json() : {})).catch(() => ({}))
})
const planted = computed(() => {
  const ps = mix.value.map((m) => ({ ...m, p: pal.value.find((q) => q.species === m.s && q.in_palette) })).filter((m) => m.p)
  return ps.map((m) => ({ ...m, photo: photos.value[m.s] }))
})
// the Species tab's cards (user 9 Dec: "in the report I want this"), at the Species tab's scale
const cardScale = computed(() => 84 / Math.max(...pal.value.map((p) => p.height_m), 10))
const maxLai = computed(() => Math.max(...pal.value.map((p) => p.lai)))

// ---- co-benefits of the area's trees, today, this project and the city's mix (user 1 Dec: "if they can be computed").
// Pollen load = sum of allergenic class (0-4, Cariñanos & Marinangeli 2021; user 13 Dec, one class for every palette species)
// * crown area * height class, unclassed species counted 0 (low) or 4 (high); carbon = 0.5 * a * (H * CD)^b (Jucker et al. 2017); diversity
// = exp(Shannon) over all the area's street trees. New trees at the palette's crowns (the same basis as the shade results).
const coef = ref(null)
onMounted(async () => { coef.value = await fetch('./species/cobenefits.json').then((r) => (r.ok ? r.json() : null)).catch(() => null) })
const H_CLASSES = [2, 6, 10, 14, 18]
function indicators(ts) {
  const C = coef.value, n = new Map()
  let lo = 0, hi = 0, carbon = 0
  for (const [sp, cd, h] of ts) {
    const c = C[sp], w = c?.[4] ?? null, gym = !!c?.[3]
    const hc = H_CLASSES.reduce((a, v) => (Math.abs(v - h) < Math.abs(a - h) ? v : a)), area = (Math.PI * cd * cd) / 4
    lo += (w ?? 0) * area * hc
    hi += (w ?? 4) * area * hc
    carbon += (0.5 * (gym ? 0.109 : 0.016) * (h * cd) ** (gym ? 1.79 : 2.013)) / 1000
    n.set(sp, (n.get(sp) ?? 0) + 1)
  }
  const N = ts.length
  const eff = Math.exp(-[...n.values()].reduce((a, k) => a + (k / N) * Math.log(k / N), 0))
  return { lo, hi, carbon, eff }
}
const cobenefits = computed(() => {
  const g = geo.value
  if (!g || !coef.value || !A.value) return null
  const T = state.trees, P = T.positions, K = T.kept
  const plane = pal.value.find((p) => !p.in_palette)?.species ?? 'Platanus × acerifolia'
  const today = g.trees.filter((t) => t.ref?.added == null).map((t) => (t.ref?.plane != null
    ? [plane, P.s0_crown_diam_m[t.ref.plane], P.s0_height_m[t.ref.plane]]
    : [K.species[t.ref.kept], K.crown_diam_m[t.ref.kept], K.height_m[t.ref.kept]]))
  const tool = g.trees.map((t) => [t.species, t.crown_diam_m, t.height_m])
  if (!today.length) return null
  const out = [['today', 'Today', indicators(today)], ['tool', 'This project', indicators(tool)]]
  if (A.value.city) {
    const repl = keptReplaced(true), cityPl = new Map(A.value.idx.map((i, k) => [i, A.value.city.planeLayout?.[k]]))
    const city = g.trees.map((t) => {
      const j = t.ref?.plane != null ? cityPl.get(t.ref.plane) : t.ref?.kept != null ? repl.get(t.ref.kept) : t.ref?.added != null ? A.value.city?.addedLayout?.[t.ref.added] : null
      const s = j != null ? pal.value[j] : null
      return s?.in_palette ? [s.species, s.crown_diam_m, s.height_m] : [t.species, t.crown_diam_m, t.height_m]
    })
    out.push(['city', "City's mix", indicators(city)])
  }
  out.push(out.splice(1, 1)[0]) // this project last (user 10 Dec)
  const t0 = out[0][2]
  return out.filter(([k]) => show[k]).map(([k, l, r]) => ({ k, l, ...r, loP: pct(r.lo, t0.lo), hiP: pct(r.hi, t0.hi), cP: pct(r.carbon, t0.carbon) }))
})

// ---- what the cost is made of ---------------------------------------------------------------------------------------
const costParts = computed(() => {
  const c = projectCost.value
  if (!c?.known || !c.total) return []
  // one colour per item, none of them green or red: a cost is neither better nor worse (user 10 Dec: "why is it all green?")
  return [['Replacements', c.n.replace, costs.replace, C.warn], ['New trees on free spots', c.n.add, costs.tree, '#C9A55C'],
    ['Transplants', c.n.move, costs.move, C.muted], ['Objects moved', c.n.object, costs.object, '#B5AC9C']]
    .filter(([, k, u]) => k && u).map(([l, k, u, color]) => ({ l, k, u, color, v: k * u, w: (100 * k * u) / c.total }))
})

// print the report alone: a new window with the page and the app's styles; colours kept (bars vanished in the PDF)
const page = ref(null)
function printReport() {
  const w = window.open('', '_blank', 'width=900,height=1200')
  if (!w) return window.print() // pop-ups blocked: print the app view instead
  const styles = [...document.querySelectorAll('style, link[rel=stylesheet]')].map((e) => e.outerHTML).join('')
  // the ECharts canvases lose their pixels when copied: the printed copy gets them as images
  const copy = page.value.cloneNode(true), src = page.value.querySelectorAll('canvas')
  copy.querySelectorAll('canvas').forEach((c, i) => {
    const img = document.createElement('img')
    img.src = src[i].toDataURL('image/png')
    img.style.width = src[i].style.width || src[i].clientWidth + 'px'
    c.replaceWith(img)
  })
  copy.querySelectorAll('img[loading=lazy]').forEach((im) => im.removeAttribute('loading'))   // lazy photos never loaded in the print window
  w.document.write(`<!doctype html><html data-theme="light"><head><meta charset="utf-8"><base href="${location.href}"><title>Project area report</title>${styles}
    <style>body{background:#fff;margin:0}*{-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}
    .report{position:static!important;max-width:none!important;padding:24px 28px!important;overflow:visible!important}
    .noprint{display:none!important}.prio{grid-template-columns:minmax(0,1fr) minmax(0,1.4fr)!important}.prio img{max-width:100%;height:auto}section{break-inside:avoid}@page{size:A4;margin:12mm}</style></head><body>${copy.outerHTML}</body></html>`)
  w.document.close()
  w.onload = () => { w.focus(); w.print() }
}
onMounted(() => window.addEventListener('print-report', printReport))
onBeforeUnmount(() => window.removeEventListener('print-report', printReport))
</script>

<template>
  <article ref="page" class="report">
    <template v-if="A && rows">
      <div class="top">
        <div>
          <h1>Project area report</h1>
          <p class="muted">{{ state.meta.site.name }}, Barcelona, {{ today }}</p>
          <p class="muted small">Shade and sponge v0.2.0; {{ label(scenario) }}; Barcelona palette, 30 species</p>
          <dl v-if="centre" class="coords">
            <dt>Centre</dt><dd>{{ centre.lat.toFixed(5) }}° N, {{ centre.lon.toFixed(5) }}° E</dd>
            <dt>EPSG:25831</dt><dd>X {{ n(centre.x) }} m, Y {{ n(centre.y) }} m</dd>
          </dl>
        </div>
        <div v-if="keys" class="keys">
          <figure>
            <svg viewBox="0 0 200 180" role="img" aria-label="Key map of Barcelona">
              <path v-for="(b, i) in keys.city" :key="i" :d="b.d" :class="['kb', { on: b.on }]" />
            </svg>
            <figcaption>Barcelona</figcaption>
          </figure>
          <figure v-if="keys.barri">
            <svg viewBox="0 0 200 180" role="img" :aria-label="`Key map of ${keys.name}`">
              <path :d="keys.barri" class="kb on" /><path :d="keys.area" class="karea" />
            </svg>
            <figcaption>{{ keys.name }}</figcaption>
          </figure>
        </div>
      </div>

      <section class="tiles">
        <div :class="rows.summer.d >= 0 ? 'up' : 'down'"><SlideIcon name="sun" :color="C.heat" /><b>{{ rows.summer.d >= 0 ? '+' : '−' }}{{ n(rows.summer.p) }}%</b><span>summer shade</span></div>
        <div :class="rows.winter.d <= 0 ? 'up' : 'down'"><SlideIcon name="snowflake" :color="C.rain" /><b>{{ rows.winter.d >= 0 ? '+' : '−' }}{{ n(rows.winter.p) }}%</b><span>winter shade</span></div>
        <div :class="rows.hot.d <= 0 ? 'up' : 'down'"><SlideIcon name="droplets" :color="C.rain" /><b>{{ short(1000 * rows.hot.d) }} L</b><span>{{ rows.hot.d <= 0 ? 'less' : 'more' }} water to flood spots</span></div>
        <div v-if="areaCover" :class="areaCover.now >= areaCover.today ? 'up' : 'down'"><ArcGauge class="tg" :value="areaCover.now" /><b>{{ areaCover.now.toFixed(1) }}%</b><span>canopy, was {{ areaCover.today.toFixed(1) }}%</span></div>
      </section>

      <section v-if="map">
        <h2><SlideIcon name="map-pin" :color="C.warn" />The area</h2>
        <div class="layers noprint" role="group" aria-label="Map layers">
          <label>Under the map <select v-model="layers.under"><option v-for="[v, l] in UNDER" :key="v" :value="v">{{ l }}</option></select></label>
          <label><input v-model="layers.trees" type="checkbox" /> Trees</label>
        </div>
        <svg class="bigmap" :viewBox="map.vb" role="img" aria-label="Map of the project area with buildings, sidewalks and trees">
          <defs><clipPath id="rclip"><rect :x="map.box[0]" :y="-map.box[3]" :width="map.w" :height="map.h" /></clipPath></defs>
          <g clip-path="url(#rclip)">
            <image v-for="(t, i) in layers.under === 'osm' ? map.osm : []" :key="'o' + i" :href="t.href" :transform="t.m" width="256.6" height="256.6" />
            <image v-if="layers.under === 'orto'" :href="map.orto" :x="map.box[0]" :y="-map.box[3]" :width="map.w" :height="map.h" preserveAspectRatio="none" />
            <image v-else-if="underFile" :href="dataUrl(underFile)" :x="map.grid.x" :y="map.grid.y" :width="map.grid.w" :height="map.grid.h"
                   preserveAspectRatio="none" opacity="0.7" style="image-rendering: pixelated" />
            <template v-if="layers.under !== 'osm'">
              <polygon v-for="(b, i) in map.bld" :key="'b' + i" :points="b" class="bld" :class="{ onorto: layers.under === 'orto' }" />
              <polyline v-for="(e, i) in map.edges" :key="'e' + i" :points="e.d" :class="['edge', e.kind]" />
            </template>
            <polygon :points="map.area" class="area" />
            <template v-if="layers.trees">
              <circle v-for="(t, i) in map.trees" :key="'t' + i" :cx="t.x" :cy="t.y" :r="t.r" :fill="t.c ?? '#c9c4b8'" :class="['tree', { old: !t.c, ring: t.ring }]" />
            </template>
          </g>
          <g class="scale" :transform="`translate(${map.box[0] + 6} ${-map.box[1] - 6}) scale(${map.w / 400})`">
            <rect x="0" y="-3" :width="20 * 400 / map.w" height="3" /><rect :x="20 * 400 / map.w" y="-3" :width="20 * 400 / map.w" height="3" class="w" />
            <text x="0" y="-6">0</text><text :x="40 * 400 / map.w" y="-6" text-anchor="end">40 m</text>
          </g>
        </svg>
        <p class="legend small"><span><i class="lg new"></i>new tree, colour of its species</span><span><i class="lg old"></i>tree kept</span>
          <span><i class="lg area"></i>project area</span></p>
        <p><template v-if="areaCover">{{ n(areaCover.area_m2) }} m², </template>{{ A.inPlanes.length + A.keptIdx.length }} street trees
          ({{ A.inPlanes.length }} plane trees), {{ A.spotIdx.length }} planting spots. <b>{{ trees }} trees are replaced</b><template v-if="state.added.length">
          and <b>{{ state.added.length }} new trees are planted</b></template>.</p>
        <p class="chips"><span v-for="u in better.up" :key="u" class="chip good">▲ {{ u }}</span><span v-for="d in better.down" :key="d" class="chip bad">▼ {{ d }}</span></p>
      </section>

      <section>
        <h2><SlideIcon name="git-compare" :color="C.muted" />The versions compared</h2>
        <div class="vers noprint" role="group" aria-label="Versions in the report">
          <button v-for="[k, l] in VERSIONS" :key="k" :class="['chip', k, { on: show[k] }]" :aria-pressed="show[k]"
                  :disabled="k === 'city' && !A.city" @click="show[k] = !show[k]">{{ l }}</button>
        </div>
        <div v-for="b in bars" :key="b.name" class="bars">
          <p class="bname"><SlideIcon v-if="BAR_ICON[b.name]" :name="BAR_ICON[b.name][0]" :color="BAR_ICON[b.name][1]" :size="18" />
            <b>{{ b.name }}</b> <span class="muted">{{ b.unit }}, {{ b.good }}</span></p>
          <div v-for="[name, v, kind] in b.vals" :key="name" class="bar">
            <span class="bl" :class="kind">{{ name }}</span>
            <span class="track">
              <span :class="['fill', kind]" :style="{ width: (78 * v) / b.max + '%' }"></span>
              <b :class="['bv', kind]" :style="{ left: `calc(${(78 * v) / b.max}% + 8px)` }">{{ short(v) }}</b>
              <span v-if="b.vals[0][2] === 'today'" class="ref" :style="{ left: (78 * b.vals[0][1]) / b.max + '%' }"></span>
            </span>
          </div>
        </div>
        <p class="small muted">{{ n(-1000 * rows.hot.d) }} litres {{ rows.hot.d <= 0 ? 'less' : 'more' }} water reach the flood hotspots in the
          2-year, 1-hour design storm<template v-if="rows.hot.c != null">; {{ n(-1000 * rows.hot.c) }} litres {{ rows.hot.c <= 0 ? 'less' : 'more' }} than the city's mix</template>.</p>
        <div v-if="map && plans.length" class="layers noprint" role="group" aria-label="Comparison map layers">
          <label>Under the maps <select v-model="plansUnder"><option v-for="[v, l] in UNDER" :key="v" :value="v">{{ l }}</option></select></label>
        </div>
        <div v-if="map && plans.length" class="plans">
          <figure v-for="p in plans" :key="p.k">
            <svg class="plan" :viewBox="map.vb" role="img" :aria-label="`Map of the area, ${p.l}`">
              <g clip-path="url(#rclip)">
                <image v-for="(t, i) in plansUnder === 'osm' ? map.osm : []" :key="'o' + i" :href="t.href" :transform="t.m" width="256.6" height="256.6" />
                <image v-if="plansUnder === 'orto'" :href="map.orto" :x="map.box[0]" :y="-map.box[3]" :width="map.w" :height="map.h" preserveAspectRatio="none" />
                <image v-else-if="plansFile" :href="dataUrl(plansFile)" :x="map.grid.x" :y="map.grid.y" :width="map.grid.w" :height="map.grid.h"
                       preserveAspectRatio="none" opacity="0.7" style="image-rendering: pixelated" />
                <template v-if="plansUnder !== 'osm'">
                  <polygon v-for="(b, i) in map.bld" :key="'b' + i" :points="b" class="bld" :class="{ onorto: plansUnder === 'orto' }" />
                  <polyline v-for="(e, i) in map.edges" :key="'e' + i" :points="e.d" :class="['edge', e.kind]" />
                </template>
                <polygon :points="map.area" class="area" />
                <circle v-for="(t, i) in p.trees" :key="'t' + i" :cx="t.x" :cy="t.y" :r="t.r" :fill="t.c ?? '#c9c4b8'" :class="['tree', { old: !t.c, ring: t.ring }]" />
              </g>
              <g class="scale" :transform="`translate(${map.box[0] + 6} ${-map.box[1] - 6}) scale(${(map.w / 400) * 1.6})`">
                <rect x="0" y="-3" :width="20 * 400 / map.w" height="3" /><rect :x="20 * 400 / map.w" y="-3" :width="20 * 400 / map.w" height="3" class="w" />
                <text x="0" y="-6">0</text><text :x="40 * 400 / map.w" y="-6" text-anchor="end">40 m</text>
              </g>
            </svg>
            <figcaption>{{ p.l }}<template v-if="p.k === 'city'">, the most likely species at each position</template></figcaption>
          </figure>
        </div>
      </section>

      <section class="wide">
        <h2><SlideIcon name="sliders-horizontal" :color="C.tree" />Priorities and options</h2>
        <div class="prio">
          <figure class="ro"><PriorityTriangle /><figcaption>The weights this project was optimised with: summer shade, winter sun, runoff</figcaption></figure>
          <figure class="ro"><TradeoffChart /><figcaption>Every layout the tool scored for the whole neighbourhood: summer shade against winter shade</figcaption></figure>
        </div>
      </section>

      <section v-if="areaCover">
        <h2><SlideIcon name="percent" :color="C.tree" />Canopy cover</h2>
        <div class="arcs">
          <figure><ArcGauge :value="areaCover.today" :size="170" /><figcaption><b>{{ areaCover.today.toFixed(1) }}%</b> today</figcaption></figure>
          <figure><ArcGauge :value="areaCover.now" :size="170" /><figcaption><b>{{ areaCover.now.toFixed(1) }}%</b> with this project</figcaption></figure>
        </div>
        <p class="small muted">The notch is the city's 30% target; the arc runs from 0 to 50%. {{ short(areaCover.crowns_m2) }} m² of crowns with this project.</p>
      </section>

      <section v-if="pie">
        <h2><SlideIcon name="chart-pie" :color="C.tree" />Species planted <span class="muted">{{ (scopeIsArea && summary?.n ? summary.eff : layoutEff)?.toFixed(1) }} effective species in the area</span></h2>
        <svg class="pie" viewBox="0 0 520 244" role="img" aria-label="Species planted, as a donut chart">
          <path v-for="s in pie.slices" :key="s.s" :d="s.d" :fill="s.color" class="slice"><title>{{ s.s }}: {{ s.k }}</title></path>
          <text :x="pie.cx" :y="pie.cy - 2" text-anchor="middle" class="pc">{{ mix.reduce((a, m) => a + m.k, 0) }}</text>
          <text :x="pie.cx" :y="pie.cy + 13" text-anchor="middle" class="ps">trees</text>
          <g v-for="s in pie.slices" :key="'l' + s.s">
            <path :d="s.line" class="leader" />
            <text :x="s.lx" :y="s.ly + 4" :text-anchor="s.anchor" class="pl"><tspan font-style="italic">{{ s.s }}</tspan> {{ s.k }}</text>
          </g>
        </svg>
      </section>

      <section v-if="planted.length" class="wide">
        <h2><SlideIcon name="tree-deciduous" :color="C.tree" />The species planted</h2>
        <div class="cards">
          <SpeciesCard v-for="m in planted" :key="m.s" :p="{ ...m.p, n: m.k, photo: m.photo }" :s="cardScale" :max-lai="maxLai" n-label="planted" />
        </div>
        <p class="small muted">Side views at one scale, with a 1.7 m person. Height, crown, clear trunk and LAI: medians of the LiDAR-measured Porta trees (ICGC 2021), LAI a LiDAR proxy; sidewalk size classes: Parcs i Jardins Plec 2024. Photos: Wikimedia Commons, each under the licence shown.</p>
      </section>

      <section class="wide">
        <h2><SlideIcon name="trees" :color="C.tree" />Tree statistics <span class="muted">the street trees of the area with this project</span></h2>
        <SpeciesStats />
      </section>

      <section v-if="cobenefits">
        <h2><SlideIcon name="heart" :color="C.heat" />Co-benefits <span class="muted">reported, not optimised</span></h2>
        <table class="cob">
          <thead><tr><th></th><th v-for="c in cobenefits" :key="c.k">{{ c.l }}</th></tr></thead>
          <tbody>
            <tr><td>Tree diversity <span class="muted">effective species</span></td><td v-for="c in cobenefits" :key="c.k">{{ c.eff.toFixed(1) }}</td></tr>
            <tr><td>Pollen load <span class="muted">% of today</span></td><td v-for="c in cobenefits" :key="c.k">{{ Math.round(c.loP) === Math.round(c.hiP) ? Math.round(c.loP) : `${Math.round(c.loP)}–${Math.round(c.hiP)}` }}</td></tr>
            <tr><td>Carbon stock <span class="muted">t of carbon</span></td><td v-for="c in cobenefits" :key="c.k">{{ c.carbon.toFixed(1) }} <span class="muted">({{ Math.round(c.cP) }}%)</span></td></tr>
          </tbody>
        </table>
        <p class="small muted">Diversity: exp(Shannon) over all the area's street trees. Pollen: allergenic class (0-4, Cariñanos and Marinangeli 2021)
          times crown area and height class; a range only where a tree's species has no class (counted as 0 and as 4). Carbon: above-ground, from height and
          crown width (Jucker et al. 2017), a lower bound. New trees at the palette's crowns, today's at their measured ones.</p>
      </section>

      <section v-if="costParts.length">
        <h2><SlideIcon name="euro" :color="C.warn" />Estimated cost</h2>
        <p class="big">€ {{ eur(projectCost.total) }}</p>
        <div class="cbar"><span v-for="c in costParts" :key="c.l" :style="{ width: c.w + '%', background: c.color }" :title="c.l"></span></div>
        <ul class="clist">
          <li v-for="c in costParts" :key="c.l"><i :style="{ background: c.color }"></i><span>{{ c.l }}</span>
            <span class="muted">{{ c.k }} at € {{ eur(c.u) }} each</span><b>€ {{ eur(c.v) }}</b></li>
        </ul>
        <p class="small muted"><template v-if="projectCost.perTree">€ {{ eur(projectCost.perTree) }} per tree. </template><template
          v-if="projectCost.perShade">€ {{ eur(projectCost.perShade) }} per 1,000 m²·h of summer shade gained. </template>
          Direct costs, no VAT or overhead, watering not priced: replacements at Parcs i Jardins' latest planting contract price, the rest from the CYPE price base.</p>
      </section>

      <section>
        <h2><SlideIcon name="triangle-alert" :color="C.muted" />Limits</h2>
        <p class="small muted">Estimates from single-tree potentials calibrated on full model runs. Heat is a shade proxy, not UTCI; runoff is
          the season-weighted 2-year, 1-hour design storm. New trees are scored at their established size. Validated for Porta (Barcelona).
          Base map © OpenStreetMap contributors (ODbL); orthophoto © ICGC (CC BY 4.0); barris © Ajuntament de Barcelona (CC BY 4.0).
          Method and data: github.com/giofox96/shade-and-sponge.</p>
      </section>
    </template>
    <p v-else>Draw a project area and run it to get the report.</p>
  </article>
</template>

<style scoped>
.report { position: absolute; inset: 0; overflow: auto; padding: 64px max(32px, calc(50% - 420px)) 120px 440px; background: var(--bg, #fff); line-height: 1.5; }
.report * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.top { display: flex; justify-content: space-between; gap: 20px; align-items: flex-start; }
h1 { font-size: 30px; margin: 0 0 4px; letter-spacing: -0.02em; }
h2 { font-size: 16px; margin: 26px 0 8px; }
h2 :deep(.sicon), .bname :deep(.sicon) { margin-right: 8px; }
h2 .muted { font-weight: 400; margin-left: 6px; }
.coords { display: grid; grid-template-columns: auto 1fr; gap: 0 10px; font-size: 12px; margin: 10px 0 0; }
.coords dt { color: var(--muted); } .coords dd { margin: 0; font-variant-numeric: tabular-nums; }
.keys { display: flex; gap: 10px; flex: none; }
figure { margin: 0; }
figcaption { font-size: 11px; color: var(--muted); text-align: center; }
.keys svg { width: 150px; height: 135px; background: var(--panel); border-radius: 12px; }
.kb { fill: var(--bg); stroke: var(--line); stroke-width: 0.6; } .kb.on { fill: color-mix(in srgb, var(--good) 30%, var(--bg)); stroke: var(--good); stroke-width: 1; }
.karea { fill: #b22c22; fill-opacity: 0.7; stroke: #b22c22; stroke-width: 1; }
.tiles { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-top: 18px; }
.tiles > div { position: relative; background: var(--panel); border-radius: 14px; padding: 14px; }
.tiles :deep(svg) { position: absolute; top: 12px; right: 12px; width: 22px; height: 22px; }
.tiles :deep(svg.tg) { width: 40px; height: 25px; opacity: 1; }
.tiles b { display: block; font-size: 28px; letter-spacing: -0.02em; }
.tiles span { font-size: 12px; color: var(--muted); }
.tiles .up b { color: var(--good); } .tiles .down b { color: var(--bad); }
.layers { display: flex; flex-wrap: wrap; gap: 14px; align-items: center; font-size: 13px; margin-bottom: 6px; }
.layers select { font: inherit; margin-left: 4px; }
.bigmap { width: 100%; height: auto; display: block; background: var(--panel); border-radius: 12px; }
.bld { fill: #dedad1; stroke: #b9b4a8; stroke-width: 0.6; vector-effect: non-scaling-stroke; }
.bld.onorto { fill: none; stroke: rgba(255, 255, 255, 0.7); }
.edge { fill: none; stroke: #8d887c; stroke-width: 0.7; vector-effect: non-scaling-stroke; } .edge.kerb { stroke: #b9b4a8; }
.area { fill: none; stroke: #283f66; stroke-width: 2; stroke-dasharray: 6 4; vector-effect: non-scaling-stroke; }
/* see-through crowns so the OpenStreetMap streets underneath stay readable (user 1 Dec) */
.tree { fill-opacity: 0.5; stroke: rgba(0, 0, 0, 0.45); stroke-width: 0.8; vector-effect: non-scaling-stroke; }
.tree.old { fill-opacity: 0.35; } .tree.ring { stroke: #2a2622; stroke-width: 1.6; }
.scale rect { fill: #2a2622; } .scale rect.w { fill: #fff; stroke: #2a2622; stroke-width: 0.5; }
.scale text { font-size: 9px; fill: #2a2622; }
.legend { display: flex; flex-wrap: wrap; gap: 14px; margin: 6px 0 0; color: var(--muted); }
.lg { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 5px; vertical-align: -1px; }
.lg.new { background: #5e8f55; } .lg.old { background: #c9c4b8; }
.lg.area { border: 1.5px dashed #283f66; border-radius: 2px; }
.chips { display: flex; flex-wrap: wrap; gap: 6px; }
.chip { font-size: 12px; padding: 3px 10px; border-radius: 999px; background: var(--panel); }
.chip.good { color: var(--good); } .chip.bad { color: var(--bad); }
.vers { display: flex; gap: 6px; margin-bottom: 10px; }
.vers .chip { border: 1px solid var(--line); opacity: 0.55; }
.vers .chip.on { opacity: 1; border-color: currentColor; }
.vers .today { color: #2A2622; } .vers .tool { color: #3F663E; } .vers .city { color: #8C6A24; }
.bars { margin-bottom: 12px; }
.bname { margin: 0 0 4px; font-size: 14px; }
.bname .muted { margin-left: 6px; }
.bar { display: grid; grid-template-columns: 120px 1fr; align-items: center; gap: 12px; font-size: 13px; margin: 6px 0; }
.bl { font-weight: 600; } .bl.today { color: #2A2622; } .bl.tool { color: #3F663E; } .bl.city { color: #8C6A24; }
/* the slides' bar charts: thick rounded bars, the value in bold after the bar, a dashed line at today's value */
.track { position: relative; height: 22px; }
.fill { position: absolute; left: 0; top: 0; height: 100%; border-radius: 5px; }
.fill.today { background: #48423C; } .fill.tool { background: #5B7A57; } .fill.city { background: #B08A3E; }
.bv { position: absolute; top: 50%; transform: translateY(-50%); font-size: 14px; font-variant-numeric: tabular-nums; white-space: nowrap; }
.bv.today { color: #2A2622; } .bv.tool { color: #3F663E; } .bv.city { color: #8C6A24; }
.ref { position: absolute; top: -4px; bottom: -4px; border-left: 1.5px dashed #2A2622; }
.plans { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px; margin-top: 12px; }
.plan { width: 100%; height: auto; background: var(--panel); border-radius: 12px; }
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 12px; }
.cards > * { break-inside: avoid; }
.prio { display: grid; grid-template-columns: 1fr 1.4fr; gap: 16px; align-items: start; }
.prio figure { margin: 0; }
.prio figcaption { font-size: 12px; color: var(--muted); margin-top: 4px; }
.ro { pointer-events: none; }
/* the tree statistics: species bars on one row, the three donuts filling the next (user 10 Dec) */
.wide :deep(.row) { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.wide :deep(.mix) { grid-column: 1 / -1; }
.cob { border-collapse: collapse; width: 100%; font-size: 13px; }
.cob th, .cob td { padding: 5px 8px; border-bottom: 0.5px solid var(--line); text-align: right; }
.cob th:first-child, .cob td:first-child { text-align: left; }
@media (max-width: 700px) { .prio { grid-template-columns: 1fr; } }
.outline { fill: color-mix(in srgb, var(--accent) 8%, transparent); stroke: var(--accent); stroke-width: 1.5; }
.arcs { display: flex; gap: 30px; }
.arcs figcaption { font-size: 13px; color: var(--text); margin-top: 4px; } .arcs b { font-size: 20px; }
.pie { width: 100%; height: auto; display: block; }
.slice { stroke: var(--bg); stroke-width: 1; }
.leader { fill: none; stroke: var(--muted); stroke-width: 0.7; }
.pl { font-size: 11px; fill: var(--text); } .pc { font-size: 22px; font-weight: 700; fill: var(--text); } .ps { font-size: 11px; fill: var(--muted); }
.big { font-size: 26px; font-weight: 700; margin: 0 0 8px; }
.cbar { display: flex; height: 18px; border-radius: 9px; overflow: hidden; gap: 2px; }
.clist { list-style: none; padding: 0; margin: 8px 0; font-size: 13px; }
.clist li { display: grid; grid-template-columns: 14px 120px 1fr auto; gap: 10px; align-items: center; padding: 3px 0; border-bottom: 0.5px solid var(--line); }
.clist i { width: 10px; height: 10px; border-radius: 2px; } .clist b { font-variant-numeric: tabular-nums; text-align: right; }
@media (max-width: 900px) { .report { padding: 64px 20px 120px; } .tiles { grid-template-columns: 1fr 1fr; } .top { flex-direction: column; } }
</style>
