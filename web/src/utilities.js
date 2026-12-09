// The designer's own underground-services plans (user 9 Dec, issue #144): a DXF or GeoJSON read in this browser only.
// The file is never uploaded, saved or exported; it replaces the synthetic layer until the page is reloaded or reset.
// Rule as scripts/utilities_conditional.py: a free spot is conditional when its pit would sit on a line (PTEV 2024 p. 31),
// pit = the 1 x 1 m minimum (§5.3.9 p. 116) as a disc of radius PIT_R around the spot (ASSUMPTION, no distance is written).
import { markRaw, watch } from 'vue'
import { state, ensureGrid, setUtilities, runArea } from './store.js'
import { makeToXY } from './pointpot.js'

export const PIT_R = 0.5 // m, ASSUMPTION (see above)
const PALETTE = [[40, 110, 210], [230, 170, 20], [210, 50, 50], [140, 80, 190], [40, 150, 70], [240, 120, 20], [20, 160, 170],
  [130, 20, 40], [120, 120, 120], [200, 90, 160]]

// the inverse of makeToXY: site metres (EPSG:25831) -> lon, lat, by the same affine fit of the grid's corners
function makeToLonLat(g) {
  const [bl, tl, , br] = g.corners
  const X0 = g.x0, Y0 = g.y1 - g.H * g.res, X1 = g.x0 + g.W * g.res, Y1 = g.y1
  return (x, y) => {
    const v = (x - X0) / (X1 - X0), u = (y - Y0) / (Y1 - Y0)
    return [bl[0] + u * (tl[0] - bl[0]) + v * (br[0] - bl[0]), bl[1] + u * (tl[1] - bl[1]) + v * (br[1] - bl[1])]
  }
}

// ASCII DXF, ENTITIES section: LWPOLYLINE, POLYLINE + VERTEX, LINE. Returns [{ layer, xy: [[x, y], ...] }] in drawing units.
function readDxf(text) {
  const t = text.split(/\r?\n/)
  const out = []
  let inEnt = false, ent = null, layer = '0', pts = [], x = null, x2 = null, poly = null
  const flush = () => {
    if (ent === 'LWPOLYLINE' && pts.length > 1) out.push({ layer, xy: pts })
    if (ent === 'LINE' && pts.length === 2) out.push({ layer, xy: pts })
  }
  for (let i = 0; i + 1 < t.length; i += 2) {
    const k = t[i].trim(), v = t[i + 1].trim()
    if (k === '0') {
      if (v === 'SECTION') continue
      flush()
      if (v === 'ENDSEC') { inEnt = false; ent = null; continue }
      if (v === 'SEQEND' && poly) { if (poly.xy.length > 1) out.push(poly); poly = null }
      ent = v; layer = '0'; pts = []
      continue
    }
    if (k === '2' && ent === null && v === 'ENTITIES') { inEnt = true; continue }
    if (!inEnt) continue
    if (k === '8') { layer = v; if (ent === 'POLYLINE') poly = { layer: v, xy: [] } }
    else if (k === '10') x = +v
    else if (k === '20') { if (ent === 'VERTEX' && poly) poly.xy.push([x, +v]); else pts.push([x, +v]) }
    else if (k === '11') x2 = +v
    else if (k === '21' && ent === 'LINE') pts.push([x2, +v])
  }
  flush()
  if (!out.length && /^\s*AC10/.test(text.slice(0, 40))) throw new Error('this is a DWG, save it as DXF (ASCII) first')
  return out
}

// GeoJSON lines (and polygon rings), in EPSG:25831 metres or in lon/lat; the layer is a "network"/"layer" property if any
function readGeojson(j, toXY) {
  const feats = j.type === 'FeatureCollection' ? j.features : j.type === 'Feature' ? [j] : [{ geometry: j, properties: {} }]
  const out = []
  for (const f of feats) {
    const g = f.geometry, p = f.properties ?? {}
    const layer = String(p.network ?? p.layer ?? p.Layer ?? p.name ?? 'lines')
    const parts = !g ? [] : g.type === 'LineString' ? [g.coordinates] : g.type === 'MultiLineString' || g.type === 'Polygon' ? g.coordinates
      : g.type === 'MultiPolygon' ? g.coordinates.flat() : []
    for (const c of parts) if (c.length > 1) out.push({ layer, xy: c.map(([a, b]) => (Math.abs(a) <= 180 && Math.abs(b) <= 90 ? toXY(a, b) : [a, b])) })
  }
  return out
}

// distance from point (px, py) to the segment a-b
function segDist(px, py, [ax, ay], [bx, by]) {
  const dx = bx - ax, dy = by - ay, L = dx * dx + dy * dy
  const t = L ? Math.max(0, Math.min(1, ((px - ax) * dx + (py - ay) * dy) / L)) : 0
  return Math.hypot(px - (ax + t * dx), py - (ay + t * dy))
}

// flag the spots from the lines of the layers that are switched on
export async function flagSpots() {
  const U = state.utilities, S = state.trees.spots, toXY = makeToXY(state.meta.grid)
  const on = new Set(state.utilPlan.layers.filter((l) => l.on).map((l) => l.name))
  const lines = U.lines.filter((l) => on.has(l.layer))
  S.utility_conditional = S.lon.map((lon, s) => {
    const [px, py] = toXY(lon, S.lat[s])
    return lines.some((l) => l.box[0] - PIT_R <= px && px <= l.box[2] + PIT_R && l.box[1] - PIT_R <= py && py <= l.box[3] + PIT_R &&
      l.xy.some((q, k) => k > 0 && segDist(px, py, l.xy[k - 1], q) <= PIT_R)) ? 1 : 0
  })
  state.utilPlan.flagged = S.utility_conditional.reduce((a, b) => a + b, 0)
  state.addedVersion++
  if (state.area) await runArea(state.area.weights)
}

export async function loadUtilityPlans(file) {
  await ensureGrid()
  const g = state.meta.grid, toXY = makeToXY(g), toLL = makeToLonLat(g)
  const text = await file.text()
  const raw = /\.dxf$/i.test(file.name) ? readDxf(text) : readGeojson(JSON.parse(text), toXY)
  // keep the lines that reach the site (+ 200 m): a plan in another CRS or of another place leaves nothing
  const X0 = g.x0 - 200, X1 = g.x0 + g.W * g.res + 200, Y0 = g.y1 - g.H * g.res - 200, Y1 = g.y1 + 200
  const lines = raw.filter((l) => l.xy.every(([x, y]) => isFinite(x) && isFinite(y)))
    .map((l) => ({ ...l, box: [Math.min(...l.xy.map((q) => q[0])), Math.min(...l.xy.map((q) => q[1])), Math.max(...l.xy.map((q) => q[0])), Math.max(...l.xy.map((q) => q[1]))] }))
    .filter((l) => l.box[2] >= X0 && l.box[0] <= X1 && l.box[3] >= Y0 && l.box[1] <= Y1)
  if (!raw.length) throw new Error('no lines found (DXF: LWPOLYLINE, POLYLINE or LINE; GeoJSON: LineString)')
  if (!lines.length) throw new Error(`${raw.length} lines, none on this site: the plan must be in EPSG:25831 (ETRS89 / UTM 31N) metres or in lon/lat`)
  const names = [...new Set(lines.map((l) => l.layer))].sort()
  const layers = names.map((name, k) => ({ name, on: true, color: PALETTE[k % PALETTE.length], n: lines.filter((l) => l.layer === name).length }))
  const color = Object.fromEntries(layers.map((l) => [l.name, l.color]))
  const S = state.trees.spots
  if (!S.utility_synthetic) S.utility_synthetic = S.utility_conditional ?? null // to go back to the synthetic layer
  state.utilities = markRaw({
    site: state.site, lines,
    features: lines.map((l) => ({ geometry: { coordinates: l.xy.map(([x, y]) => toLL(x, y)) }, properties: { network: l.layer, color: color[l.layer] } })),
  })
  state.utilPlan = { name: file.name, layers, flagged: 0 }
  state.showUtilities = true
  await flagSpots()
}

export async function toggleLayer(l) {
  l.on = !l.on
  await flagSpots()
}

// forget the plans: back to the synthetic layer (or none)
export async function clearUtilityPlans() {
  const S = state.trees.spots
  if ('utility_synthetic' in S) { S.utility_conditional = S.utility_synthetic ?? undefined; delete S.utility_synthetic }
  state.utilities = null
  state.utilPlan = null
  await setUtilities(!!state.meta.utilities)
  state.addedVersion++
  if (state.area) await runArea(state.area.weights)
}

// another site: its own spots, so the plans no longer apply
watch(() => state.site, () => { if (state.utilPlan && state.utilities?.site !== state.site) state.utilPlan = null })
