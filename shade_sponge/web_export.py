"""Export one site for the web app: python -m shade_sponge.web_export [site] [--palette=barcelona] [--size=exact|at_most]
[--trunk=CLASS] (run python -m shade_sponge with the same options first; the barcelona palette goes to
web/public/data/<site>-barcelona/). The published app uses the thesis configuration: --size=exact --trunk=TERCERA.
Writes web/public/data/<site>/: meta.json (palette, scenarios + metrics, sensitivity, overlays), trees.json (positions,
kept trees, layouts), potentials.json (per-position potentials + fit, for live optimisation), buildings.geojson,
overlay PNGs. Coordinates in WGS84; heights in m above local ground (the web map is flat).
Any other barri (user 28 Nov, "every barri like Porta"): python -m shade_sponge.web_export "<barri>" --size=exact --trunk=TERCERA
after its run (scripts/run_barris.py): it reads the barri's own files (barris/<slug>/, tool_v0_summary_<slug>..., the
exchange layouts) and writes web/public/data/<slug>/. Free spots appear only if <slug>_planting_spots.csv exists; the canopy
cover is then read from the site grid (1 m, LiDAR canopy + street crowns), marked approx. Validated for Porta only."""
import sys, json, glob, gzip, numpy as np, pandas as pd, geopandas as gpd
from scipy import ndimage
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from pyproj import Transformer
from PIL import Image
from rasterio.features import rasterize
from shapely.geometry import Point
from .site import load_site, rc, species_lidar, slug, ROOT, DB, EX
from . import heat, layout, season, runoff

# Palette order, in the deck's "Earth" tones (scripts/make_infographics.py); fixed order validated for colour-vision
# deficiency on adjacent slots and >= 3:1 contrast on the page background #F2F0EA (dataviz palette check, 25 Oct)
COLORS = ["#3e8a3a", "#2f5fa8", "#b07a12", "#a33f5e", "#6e7a1e", "#8a4e9a", "#b8502a"]
# Barcelona palette (too many species for distinct hues): hue = leaf habit (ochre = loses its leaves, green = keeps
# them), lightness = crown size (< 4.5 / 4.5–7 / > 7 m)
CLASS_COLORS = {"deciduous": ["#d9b871", "#b08a2e", "#7a5c14"], "evergreen": ["#9dbb8f", "#5e8f55", "#2f5230"],
                "semi-deciduous": ["#a3a35a"] * 3}
habit_class = lambda h: "evergreen" if h == "evergreen" else "semi-deciduous" if h == "semi-deciduous" else "deciduous"
size_class = lambda d: 0 if d < 4.5 else 1 if d < 7 else 2
PLANE = "Platanus × acerifolia"

args = [a for a in sys.argv[1:] if not a.startswith("--")]
title = args[0] if args else "Porta"
name = slug(title)
porta = name == "porta"
# the picker matches barris by their official name: a slug given on the command line ("la-verneda-i-la-pau") becomes the
# name in web/public/data/barris.geojson, else the map draws the city view's flat dots under the site's own trees
_official = {slug(f["properties"]["name"]): f["properties"]["name"]
             for f in json.load(open(ROOT / "web/public/data/barris.geojson", encoding="utf-8"))["features"]}
title = _official.get(name, title)
kind = "barcelona" if "--palette=barcelona" in sys.argv else "city"
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--") and "=" in a)
size_rule, trunk = opt.get("size"), opt.get("trunk")
ptag = "" if kind == "city" else "_barcelona"
tag = ("" if porta else f"_{name}") + ptag + (f"_size{size_rule}" if size_rule else "") + (f"_trunk{trunk}" if trunk else "")   # as __main__
# --scenario=A: a barri with no planes (la Clota, Ciutat Meridiana, Torre Baró; user 11 Dec): today's trees and the free
# spots only, from its add-only run (python -m shade_sponge "<barri>" --scenario=A ...). Same files, no positions or layouts.
add_only = opt.get("scenario") == "A"
tag += "_scA" if add_only else ""
stage = "" if trunk in (None, "TERCERA") else "-" + trunk.lower()     # growth stage: SEGONA ≈ 10 years after planting
out = ROOT / "web/public/data" / (name + ptag.replace("_", "-") + stage)
out.mkdir(parents=True, exist_ok=True)
site = load_site(name)
o = json.load(open(EX / "site_origin.json"))
to_ll = Transformer.from_crs(25831, 4326, always_xy=True).transform
S = pd.read_csv(DB / f"tool_v0_summary{tag}.csv")
pal = layout.palette(site, kind, trunk)
if add_only:                                   # no planes: empty positions and layouts; today (S0) is the only scenario
    g_ = [layout.slug(s) for s in pal.species]
    P = pd.DataFrame(columns=["tree_id", "sun_share_summer", "sun_share_winter", "drains_to_hotspot", "water_convergence_m2"]
                     + [f"{k}_{x}" for k in ("shade_summer_m2h", "shade_winter_m2h", "water_m3") for x in g_])
    L = pd.DataFrame(columns=["scenario", "tree_id", "species", "crown_diam_m", "height_m", "crown_base_m"])
    S = S[S.scenario == "S0_current"]
else:
    day = sorted(glob.glob(str(EX / f"to_gh/positions_tool_v0{tag}_2*.csv")))[-1][-12:-4]
    P = pd.read_csv(EX / f"to_gh/positions_tool_v0{tag}_{day}.csv")
    L = pd.read_csv(EX / f"to_gh/layouts_tool_v0{tag}_{day}.csv")
pos = site.trees[site.trees.is_plane].reset_index(drop=True)
assert list(pos.tree_id) == list(P.tree_id)
r6 = lambda a: np.round(np.asarray(a, float), 6).tolist()
r2 = lambda a: np.round(np.asarray(a, float), 2).tolist()

# palette (+ the current plane, display only)
sp = list(pal.species) + [PLANE]
phen = season.PHEN
lid = species_lidar(layout.palette_names(kind)[1])
palette = []
for i, s in enumerate(sp):
    row = pal[pal.species == s].iloc[0] if s in set(pal.species) else None
    if kind == "city" or s == PLANE:
        color = COLORS[i] if i < len(COLORS) else "#7d776b"
    else:
        color = CLASS_COLORS[habit_class(phen.loc[s, "leaf_habit"])][size_class(float(lid.loc[s, "crown_diam_med"]))]
    tr = (row.crown_diam_m, row.height_m, row.crown_base_m, row.lai) if row is not None else \
        tuple(lid.loc[s, k] for k in ("crown_diam_med", "height_med", "crown_base_med", "lai_proxy_med"))   # plane: display only
    palette.append(dict(species=s, short=s.split()[0], color=color,
                        crown_diam_m=float(tr[0]), height_m=float(tr[1]), crown_base_m=float(tr[2]), lai=float(tr[3]),
                        trunk_class=row.trunk_class if row is not None else None,
                        size_class=layout.SIZE_CLASS.get(s.replace("×", "x")),
                        cap=int(row.cap) if row is not None else None, in_palette=row is not None,
                        leaf_habit=phen.loc[s, "leaf_habit"], leaf=[float(phen.loc[s, f"m{m:02d}"]) for m in range(1, 13)],
                        leaf_basis=phen.loc[s, "months_basis"], source=phen.loc[s, "source"]))

# scenarios with metrics (layout species per position only for the ones in the layouts file)
idx = {s: i for i, s in enumerate(sp)}
metrics = ["shade_summer_m2h", "shade_winter_m2h", "runoff_hot_m3", "runoff_m3", "interception_m3", "canopy_pct"]
scen, layouts = [], {}
for _, r in S.iterrows():
    sc = r.scenario
    w = [float(x) for x in sc[4:].replace("s", "").replace("w", "").replace("r", "").split("_")] if sc.startswith("S4") else None
    scen.append(dict(id=sc, group=sc[:3] if sc.startswith(("S1a", "S1b")) else sc[:2], weights=w, pareto=bool(r.pareto), in_layouts=sc in set(L.scenario),
                     metrics={m: round(float(r[m]), 1) for m in metrics},
                     counts={s: int(r[s]) for s in pal.species if not pd.isna(r[s])}))
for sc, d in L.groupby("scenario"):
    d = d.set_index("tree_id").loc[P.tree_id]
    layouts[sc] = [idx[s] for s in d.species.map(lambda x: x if x in idx else PLANE)]
s0 = L[L.scenario == "S0_current"].set_index("tree_id").loc[P.tree_id]
if add_only:
    layouts["S0_current"] = []

# positions, kept trees
lon, lat = to_ll(pos.x.values, pos.y.values)
kept = site.trees[~site.trees.is_plane & (site.trees.flag == "ok")]
sw = pd.read_csv(DB / ("porta_sidewalk_width.csv" if porta else f"barris/{name}/sidewalk_width.csv")).set_index("tree_id")   # scripts/porta_sidewalk_width.py
sw = sw.reindex(columns=sw.columns.union(["ray_x0", "ray_y0", "ray_x1", "ray_y1", "pit_min_m2", "pit_basis"], sort=False))   # older barri runs: no rays, no pits
# planting spots (scripts/porta_planting_spots.py): free and conditional ones (scripts/porta_spot_classes.py, user decision
# 18 Nov) and, since 27 Nov, the blocked ones for the map legend. Still an upper bound, see shade_sponge/README.md "Additions"
sp_f = DB / f"{name}_planting_spots.csv"
sp_ = pd.read_csv(sp_f) if sp_f.exists() else pd.DataFrame(columns=["spot_id", "x", "y", "size_class", "width_m"])
if "spot_class" not in sp_:
    sp_["spot_class"] = np.where(sp_.get("excluded_by", pd.Series("", index=sp_.index)).fillna("") == "", "free", "blocked")
sp_ = pd.concat([sp_[sp_.spot_class != "blocked"], sp_[sp_.spot_class == "blocked"]])   # blocked last: shown on the map (red centre), never planted
slon, slat = to_ll(sp_.x.values, sp_.y.values)
klon, klat = to_ll(kept.x.values, kept.y.values)


def sidewalk(ids):
    """Sidewalk width, flag, size class and measuring ray [lon0, lat0, lon1, lat1] (facade foot -> kerb; None if unmeasured)."""
    w = sw.reindex(ids)
    a, b = to_ll(w.ray_x0.fillna(0).values, w.ray_y0.fillna(0).values)
    c, d = to_ll(w.ray_x1.fillna(0).values, w.ray_y1.fillna(0).values)
    ray = [[round(float(v), 6) for v in r] if ok else None for r, ok in zip(zip(a, b, c, d), w.ray_x0.notna())]
    return dict(sw_width_m=[None if pd.isna(v) else round(float(v), 2) for v in w.width_m], sw_flag=w.flag.fillna("none").tolist(),
                sw_size_class=w.size_class.fillna("check").tolist(), sw_ray=ray,
                # minimum pit area of the 2011 street-tree guide p.25 (scripts/porta_sidewalk_width.py): a standard, not a measured pit
                pit_min_m2=[None if pd.isna(v) else float(v) for v in w.pit_min_m2],
                pit_basis=w.pit_basis.fillna("none").tolist())



def utility_flags(ids):
    """Pit over a SYNTHETIC buried service, per spot (scripts/synthetic_utilities.py), or nothing. Never the real flags of
    scripts/utilities_conditional.py (<name>_spots_utilities.csv, from the eWise plans): the public app shows synthetic data
    only, and scripts/check_public_data.py fails the publish if the flags do not match the synthetic layer."""
    f = DB / f"{name}_spots_utilities_synthetic.csv"
    if not f.exists():
        return {}
    u = pd.read_csv(f, comment="#").set_index("spot_id").utility_conditional
    return dict(utility_conditional=u.reindex(ids).fillna(0).astype(int).tolist())


trees = dict(
    positions=dict(tree_id=P.tree_id.tolist(), lon=r6(lon), lat=r6(lat), sun_summer=r2(P.sun_share_summer),
                   sun_winter=r2(P.sun_share_winter), drains_to_hotspot=r2(P.drains_to_hotspot),
                   water_convergence_m2=P.water_convergence_m2.astype(int).tolist(),
                   s0_crown_diam_m=r2(s0.crown_diam_m.fillna(0)), s0_height_m=r2(s0.height_m.fillna(0)),
                   s0_crown_base_m=r2(s0.crown_base_m.fillna(0)), **sidewalk(P.tree_id)),
    kept=dict(tree_id=kept.tree_id.tolist(), lon=r6(klon), lat=r6(klat), species=kept.sp.tolist(), lai=r2(kept.lai),
              size_class=kept.tree_id.map(sw.size_class).fillna("check").tolist(), crown_diam_m=r2(kept.crown_diam_m),
              height_m=r2(kept.height_m), crown_base_m=r2(kept.crown_base_m), **{k: v for k, v in sidewalk(kept.tree_id).items() if k != "sw_size_class"}),
    spots=dict(id=sp_.spot_id.tolist(), lon=r6(slon), lat=r6(slat), size_class=sp_.size_class.tolist(), width_m=r2(sp_.width_m),
               spot_class=sp_.spot_class.tolist(), reasons=sp_.get("reasons", pd.Series("", index=sp_.index)).fillna("").tolist(),
               **utility_flags(sp_.spot_id)),
    layouts=layouts)
json.dump(trees, open(out / "trees.json", "w"), separators=(",", ":"))

# sidewalk edges: facade and kerb lines of the 1:1000 base map (cached WMS SVG tiles, scripts/porta_sidewalk_width.py)
import importlib.util, shapely
spec = importlib.util.spec_from_file_location("sw_lines", ROOT / "scripts/porta_sidewalk_width.py")
swl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(swl)                            # the script's work is under __main__; this only defines functions
tiles = sorted(swl.SVG.glob("facade_*.svg"))
xs = sorted({float(f.stem.split("_")[1]) for f in tiles})
ys = sorted({float(f.stem.split("_")[2]) for f in tiles})
box = shapely.box(site.x0 - 20, site.y1 - site.domain.shape[0] * site.res - 20, site.x0 + site.domain.shape[1] * site.res + 20, site.y1 + 20)
edges = []
for kind_, layer in (("facade", "facade"), ("kerb", "road")):
    for g in swl.lines(layer, xs, ys):
        g = g.intersection(box).simplify(0.2)
        for part in getattr(g, "geoms", [g]):
            if part.geom_type == "LineString" and part.length >= 1.0:
                lo, la = to_ll(*np.asarray(part.coords).T)
                edges.append(dict(type="Feature", properties=dict(kind=kind_), geometry=dict(type="LineString", coordinates=list(zip(r6(lo), r6(la))))))
json.dump(dict(type="FeatureCollection", features=edges), open(out / "sidewalks.geojson", "w"), separators=(",", ":"))

# per-position potentials (palette order) + fit, for live optimisation
g = [layout.slug(s) for s in pal.species]
kept_n = site.trees[~site.trees.is_plane].sp.value_counts().reindex(pal.species).fillna(0).astype(int)   # as layout.palette()
pot = dict(species=list(pal.species), cap=pal.cap.tolist(), n_total=len(site.trees), kept=kept_n.tolist(),
           max_share=layout.MAX_SHARE, fit=[] if add_only else layout.fits(site, pos, pal, size_rule).astype(int).tolist(),
           shade_summer=P[[f"shade_summer_m2h_{x}" for x in g]].values.tolist(),
           shade_winter=P[[f"shade_winter_m2h_{x}" for x in g]].values.tolist(),
           water=P[[f"water_m3_{x}" for x in g]].values.tolist())
json.dump(pot, open(out / "potentials.json", "w"), separators=(",", ":"))

# buildings (Porta: Grasshopper local -> UTM; a barri: its own EPSG:25831 file) -> WGS84, height above ground
if porta:
    b = gpd.read_file(EX / "to_gh/porta_buildings.geojson").set_crs(None, allow_override=True)
    b = b.set_geometry(b.translate(o["origin_x"], o["origin_y"])).set_crs(25831).to_crs(4326)
else:
    b = gpd.read_file(DB / f"barris/{name}/buildings.geojson").to_crs(4326)
b[["height_m", "geometry"]].assign(height_m=b.height_m.round(1)).to_file(out / "buildings.geojson", driver="GeoJSON",
                                                                          COORDINATE_PRECISION=6)

# overlays: RGBA PNGs on the site grid, placed by their four corners
H, W = site.domain.shape
x0, y1 = site.x0, site.y1
corners = [to_ll(x, y) for x, y in ((x0, y1 - H), (x0, y1), (x0 + W, y1), (x0 + W, y1 - H))]   # bl, tl, tr, br
show = site.domain & ~site.roof
suns = {s: heat.design_suns(site, s) for s in heat.SEASONS}
lits = {s: [heat.sunlit(site, *x) for x in suns[s]] for s in heat.SEASONS}
sun = {s: np.mean(lits[s], axis=0) for s in heat.SEASONS}
ramp = lambda name, *c: LinearSegmentedColormap.from_list(name, c)   # one-hue ramps in the deck's "Earth" palette
layers = [("sun_winter", "Winter sun (15 Jan 10–15 h)", sun["winter"], ramp("stone_ochre", "#b3bab9", "#ba9546"), 0, 1),
          ("sun_summer", "Summer sun (15 Jul 12–17 h)", sun["summer"], ramp("stone_ochre", "#b3bab9", "#ba9546"), 0, 1),
          ("water", "Water convergence (log10 upstream m²)", np.log10(np.maximum(site.acc, 1)), ramp("bone_inkblue", "#f2f0ea", "#283f66"), 0, 5),
          ("hotspots", "Flood hotspots (hazard index ≥ 40)", site.hot.astype(float), ramp("bone_rust", "#f2f0ea", "#663825"), 0, 1.2)]
overlays = []
for key, label, a, cmap, vmin, vmax in layers:
    rgba = cmap((np.clip(a, vmin, vmax) - vmin) / (vmax - vmin))
    rgba[..., 3] = np.where(show & ((a > 0) if key == "hotspots" else True), 0.85, 0)
    plt.imsave(out / f"{key}.png", rgba)
    # 64-colour palette PNG: same look, about a tenth of the bytes (a large barri's water layer went from 3.2 MB)
    Image.open(out / f"{key}.png").quantize(64, method=Image.Quantize.FASTOCTREE).save(out / f"{key}.png", optimize=True)
    overlays.append(dict(id=key, label=label, file=f"{key}.png", cmap=cmap.name, vmin=vmin, vmax=vmax))

# site grid for in-browser point potentials (web/src/pointpot.js): sun bits per design hour, ground flags, façade distance
bits = {s: sum(l.astype(np.uint8) << h for h, l in enumerate(lits[s])).astype(np.uint8) for s in lits}
flags = (show.astype(np.uint8) | (site.to_hot.astype(np.uint8) << 1) | (site.roof.astype(np.uint8) << 2)).astype(np.uint8)
# bit 3: canopy today (LiDAR canopy outside the street crowns + the street-tree crown discs), for a project area's own cover
ok_ = site.trees[site.trees.flag == "ok"]
crowns_ = rasterize(((Point(r.x, r.y).buffer(r.crown_diam_m / 2), 1) for r in ok_.itertuples()), out_shape=site.domain.shape,
                    transform=site.transform, fill=0).astype(bool)
flags |= ((site.background | (crowns_ & site.domain & ~site.roof)).astype(np.uint8) << 3)
fac = (ndimage.distance_transform_edt(~(site.roof | (site.bldg_h > 3))) * site.res * 10).clip(0, 65535).astype("<u2")
with gzip.open(out / "grid.bin.gz", "wb") as f:
    f.write(bits["summer"].tobytes() + bits["winter"].tobytes() + flags.tobytes() + fac.tobytes())
model = dict(suns={s: [[round(a, 6), round(z, 6)] for a, z in suns[s]] for s in suns},
             months={s: heat.SEASONS[s]["month"] for s in heat.SEASONS}, K=heat.K, Z_PED=heat.Z_PED, OP_BARE=heat.OP_BARE,
             R_OFF=season.R_OFF, s_mm_per_lai=runoff.P_["s_mm_per_lai"], p_mm=round(runoff.design_storm(2, 60), 2),
             storms=[[int(m), float(w)] for m, w in season.STORM.items()])
grid = dict(W=W, H=H, res=site.res, x0=x0, y1=y1, corners=[r6(c) for c in corners], file="grid.bin.gz",
            origin=[o["origin_x"], o["origin_y"]])                  # Grasshopper local origin (exchange/site_origin.json)
sens = pd.read_csv(DB / "tool_v0_sensitivity.csv") if kind == "city" and porta else pd.DataFrame()   # sensitivity: Porta, city palette
# canopy cover vs the plan's target: today's measured cover (LiDAR CHM > 2 m) is the anchor; layouts add the change of
# the crown-disc model (canopy_pct), which reads higher than the CHM in absolute terms (shade_sponge/README.md)
cc_f = DB / f"{name}_canopy_cover.csv"
if cc_f.exists():
    cc = pd.read_csv(cc_f).iloc[0]
    cover = dict(measured_pct=round(100 * float(cc.canopy_cover), 2), target_pct=round(100 * float(cc.target), 1), area_m2=round(float(cc.area_ha) * 1e4))
else:   # no 0.5 m CHM run for this barri: the 1 m site grid (canopy bit of grid.bin), inside the barri, an approximation
    can = (site.background | (crowns_ & site.domain & ~site.roof)) & site.domain
    cover = dict(measured_pct=round(100 * float(can.sum()) / float(site.domain.sum()), 2), target_pct=30.0,
                 area_m2=round(float(site.domain.sum()) * site.res ** 2), approx=True)
cover["s0_disc_pct"] = float(S.set_index("scenario").loc["S0_current", "canopy_pct"])
if porta and kind == "city" and trunk == "TERCERA" and size_rule == "exact":   # the additions run uses this configuration
    a_ = pd.read_csv(DB / "additions_summary.csv").set_index("scenario")
    cover["additions"] = dict(spots=int(a_.loc["A_Opt", "n_new"]), opt_pts=round(float(a_.loc["A_Opt", "canopy_pct"] - a_.loc["S0_current", "canopy_pct"]), 2),
                              city_pts=round(float(a_.filter(regex="^A_S1a", axis=0).canopy_pct.mean() - a_.loc["S0_current", "canopy_pct"]), 2))
lon_c, lat_c = to_ll(x0 + W / 2, y1 - H / 2)
leaf_by_species = {s: [float(phen.loc[s, f"m{m:02d}"]) for m in range(1, 13)] for s in sorted(set(kept.sp)) if s in phen.index}
# leaf habit of the other kept species without a leaf calendar (databases/traits/leaf_habit_extra.csv, sourced per species)
oh = pd.read_csv(DB.parent / "traits/leaf_habit_extra.csv").set_index("species").habit
habit_by_species = {s: oh[s] for s in sorted(set(kept.sp)) if s not in phen.index and s in oh.index}
meta = dict(palette_kind=kind, run=dict(size_rule=size_rule, trunk_class=trunk), s1a_mix=layout.S1A_MIX, cover=cover,
            leaf_by_species=leaf_by_species, habit_by_species=habit_by_species, grid=grid, model=model, site=dict(name=title if not porta else "Porta", validated=porta, center=[round(lon_c, 6), round(lat_c, 6)], corners=[r6(c) for c in corners]),
            palette=palette, scenarios=scen, overlays=overlays, storm="PDISBA T = 2 yr, 1 h (31.9 mm), season-weighted",
            sensitivity=sens.to_dict(orient="records"),
            assumptions=["Leafless crown opacity 0.35 (test 0.25–0.54)", "Design days 15 Jul 12–17 h CEST and 15 Jan 10–15 h CET (summer window = the decided heat-metric window, 12–17 h local clock; the day is an assumption)",
                         "Runoff reaches a hotspot only within 100 m of flow path", "Tipuana half-leafed in April; class-default leaf months for most deciduous species"])
json.dump(meta, open(out / "meta.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("wrote", out, sorted(p.name for p in out.iterdir()))
