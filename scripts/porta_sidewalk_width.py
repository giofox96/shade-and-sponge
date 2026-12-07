"""Sidewalk width at each street tree of Porta (default) or of any barri, from the city's 1:1000 topographic map (WMS vectors).

Source: Ajuntament de Barcelona, Mapa base topografic 1:1000, WMS http://w133.bcn.cat/WMSTOPOGRAFIC/service.svc/get
(open data `mapa-base-topografic`, CC BY 4.0). Layers: facade lines and road lines (kerbs), fetched as SVG in tiles
because the 652 MB GeoPackage download keeps failing (notes/sidewalk_width.md).
Input:  exchange/to_gh/porta_trees_lidar.csv (tree positions, local coords; origin in exchange/site_origin.json)
        or, with a barri name (python scripts/porta_sidewalk_width.py "Sant Antoni"), databases/barcelona/barris/<slug>/trees_lidar.csv
        (scripts/bcn_lidar_barri.py, EPSG:25831). Run on the PC: the WMS blocks the cloud.
Output: databases/barcelona/porta_sidewalk_width.csv or barris/<slug>/sidewalk_width.csv; raw SVG tiles cached in databases/barcelona/raw/topo_1000/svg/
Width = distance from the nearest facade, through the tree, to the first long road line beyond it (the kerb).
For "ok" trees the two ends of that measuring ray are written too: facade foot (ray_x0, ray_y0) and kerb point (ray_x1, ray_y1), EPSG:25831.
Size class per sidewalk type: Parcs i Jardins, Plec de prescripcions tècniques per al disseny, l'execució i la recepció
d'espais verds, rev. May 2024 ("Plec 2024"), §5.3.6 p.108 (same classes as the 2011 street-tree guide pp. 22-23).
Trees not bounded by a facade (flags median / no_facade / no_kerb) keep size_class "check"; for them strip_width_m is
the distance between the two road lines on either side of the tree, along the perpendicular to the nearest one.
It is provisional: a visual check of 16 cases found it plausible on wide medians and boulevards (Meridiana) but wrong
where the tree stands on a road line inside a narrow band (notes/sidewalk_width.md, QA section).
pit_min_m2 = minimum tree-pit area for that sidewalk class, 2011 guide p.25 ("El disseny dels escocells"): narrow and
medium street 1 m2, wide street 1.5 m2 (printed as "1,5 m2 (1,2 x 1,2 m)"). Plec 2024 §5.3.9 p.116 sets 1 x 1 m as the
minimum for every street and 1.5 x 1.5 m as the optimum where possible, with no class split; the 2011 split is kept here. A regulation minimum, not a measured pit:
no open source gives pit size per tree (Open Data inventory and the 1:1000 map checked, 22 Nov 2026).
Trees with no sidewalk class (size_class "check" or "none") get 1 m2, the minimum the guide sets for every street type
(pit_basis "floor"); classed trees have pit_basis "class".
"""
import json, pathlib, re, sys, time, numpy as np, pandas as pd, requests
import geopandas as gpd
from shapely.geometry import LineString, Point, Polygon
from shapely.strtree import STRtree

ROOT = pathlib.Path(__file__).resolve().parents[1]
SVG = ROOT / "databases/barcelona/raw/topo_1000/svg"
WMS = "http://w133.bcn.cat/WMSTOPOGRAFIC/service.svc/get"
LAYERS = {"facade": "Línies_construccions_façanes", "road": "Línies_comunicacions", "building": "Polígons_construccions"}
TILE, PX = 250.0, 2500                  # 250 m tiles at 0.1 m per SVG unit
RAY, MIN_KERB = 30.0, 4.0               # ASSUMPTION: max sidewalk search 30 m; kerb lines >= 4 m (skips tree-pit edges)
TOL = 1.0                               # ASSUMPTION: tree points sit at the pit, up to 1 m past the kerb line


def fetch(layer, x0, y0, size=TILE, px=PX):
    f = SVG / (f"{layer}_{int(x0)}_{int(y0)}.svg" if size == TILE else f"{layer}_{int(x0)}_{int(y0)}_{int(size)}.svg")
    if not f.exists():
        q = dict(SERVICE="WMS", VERSION="1.3.0", REQUEST="GetMap", LAYERS=LAYERS[layer], STYLES="", CRS="EPSG:25831",
                 BBOX=f"{x0},{y0},{x0 + size},{y0 + size}", WIDTH=px, HEIGHT=px, FORMAT="image/svg+xml")
        for k in range(5):
            try:
                r = requests.get(WMS, params=q, timeout=120)
                r.raise_for_status()
                if "<svg" not in r.text[:1000]:                 # the WMS answers errors as XML with status 200
                    raise RuntimeError(f"WMS error for {f.name}: {r.text[:300]}")
                f.write_text(r.text, encoding="utf-8")
                break
            except requests.RequestException:
                time.sleep(5 * (k + 1))
        else:
            raise RuntimeError(f"WMS failed for {f.name}")
    return f.read_text(encoding="utf-8")


def parse(svg, x0, y0, size=TILE, px=PX):
    """SVG path d-strings (absolute/relative M, L, H, V, Z) -> LineStrings in EPSG:25831."""
    s = px / size
    out = []
    for d in re.findall(r'<path[^>]*\sd="([^"]+)"', svg):
        cur, pts = (0.0, 0.0), []
        for cmd, args in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
            v = [float(a) for a in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", args)]
            if cmd not in "MmLlHhVvZz":
                raise ValueError(f"unsupported SVG command {cmd}")
            if cmd in "Mm" and len(pts) > 1:
                out.append(pts)
            if cmd in "Mm":
                pts = []
            if cmd in "Zz" and pts:
                pts.append(pts[0])
            step = 1 if cmd in "HhVv" else 2
            for k in range(0, len(v) - step + 1, step):
                if cmd in "ML": cur = (v[k], v[k + 1])
                elif cmd in "ml": cur = (cur[0] + v[k], cur[1] + v[k + 1])
                elif cmd == "H": cur = (v[k], cur[1])
                elif cmd == "h": cur = (cur[0] + v[k], cur[1])
                elif cmd == "V": cur = (cur[0], v[k])
                else: cur = (cur[0], cur[1] + v[k])
                pts.append(cur)
        if len(pts) > 1:
            out.append(pts)
    return [LineString([(x0 + u / s, y0 + size - v / s) for u, v in line]) for line in out]


def buildings(bounds):
    """Building polygons of the 1:1000 map (layer Polígons_construccions) over bounds, as a GeoDataFrame in EPSG:25831.
    One square request (1 m per SVG unit, coordinates kept to 1 cm), so no polygon is cut at a tile seam.
    Subpaths of one path are combined even-odd (holes = courtyards). The layer has no attributes."""
    x0, y0, x1, y1 = bounds
    size = float(np.ceil(max(x1 - x0, y1 - y0)))
    # shortcut: one request per site; split into tiles + merge at seams if the WMS refuses large sizes (big barris)
    svg = fetch("building", x0, y0, size, int(size))
    out = []
    for d in re.findall(r'<path[^>]*\sd="([^"]+)"', svg):
        rings = [Polygon(r.coords).buffer(0) for r in parse(f'<path d="{d}"/>', x0, y0, size, int(size)) if len(r.coords) >= 3]
        if not rings:
            continue
        g = rings[0]
        for r in rings[1:]:
            g = g.symmetric_difference(r)
        out.append(g)
    b = gpd.GeoDataFrame(geometry=out, crs=25831)
    return b[b.area > 0].explode(index_parts=False).reset_index(drop=True)


def lines(layer, xs, ys):
    return [g for x0 in xs for y0 in ys for g in parse(fetch(layer, x0, y0), x0, y0)]


def strip_width(p, road, tr):
    """Width of the strip between the road line nearest to p and the first road line on the other side (<= RAY)."""
    g = road[tr.nearest(p)]
    q, d0 = g.interpolate(g.project(p)), g.distance(p)
    if d0 < 0.05 or d0 > RAY:
        return np.nan
    u = (np.array([p.x, p.y]) - np.array([q.x, q.y])) / d0
    ray = LineString([(p.x, p.y), (p.x + u[0] * RAY, p.y + u[1] * RAY)])
    d = [Point(p.x, p.y).distance(h) for h in (ray.intersection(road[j]) for j in tr.query(ray)) if not h.is_empty]
    d = [x for x in d if x > 0.05]
    return d0 + min(d) if d else np.nan


def size_class(w):
    return np.select([w < 2.5, w < 3.5, w <= 6.0], ["none", "small", "medium"], "large")


PIT_MIN_M2 = {"small": 1.0, "medium": 1.0, "large": 1.5}   # 2011 guide p.25
PIT_FLOOR_M2 = 1.0                                          # guide minimum for any street: "none"/"check" trees


if __name__ == "__main__":
    SVG.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(ROOT))
    from shade_sponge.site import slug
    s = slug(sys.argv[1]) if len(sys.argv) > 1 else "porta"
    if s == "porta":
        o = json.load(open(ROOT / "exchange/site_origin.json"))
        t = pd.read_csv(ROOT / "exchange/to_gh/porta_trees_lidar.csv")
        X, Y = t.x + o["origin_x"], t.y + o["origin_y"]
        dest = ROOT / "databases/barcelona/porta_sidewalk_width.csv"
    else:
        t = pd.read_csv(ROOT / f"databases/barcelona/barris/{s}/trees_lidar.csv")
        X, Y = t.x, t.y
        dest = ROOT / f"databases/barcelona/barris/{s}/sidewalk_width.csv"
    xs = np.arange(np.floor((X.min() - RAY) / TILE) * TILE, X.max() + RAY, TILE)
    ys = np.arange(np.floor((Y.min() - RAY) / TILE) * TILE, Y.max() + RAY, TILE)
    fac, road = lines("facade", xs, ys), lines("road", xs, ys)
    road = [g for g in road if g.length >= MIN_KERB]
    tf, tr = STRtree(fac), STRtree(road)
    rows, NO_RAY = [], (np.nan,) * 4
    for tid, x, y in zip(t.tree_id, X, Y):
        p = Point(x, y)
        i = tf.nearest(p)
        df = fac[i].distance(p)
        if df > RAY:
            rows.append((tid, np.nan, df, "no_facade") + NO_RAY); continue
        q = fac[i].interpolate(fac[i].project(p))            # foot of the perpendicular on the facade
        u = (np.array([x, y]) - np.array([q.x, q.y])) / max(df, 1e-6)
        ray = LineString([(q.x, q.y), (q.x + u[0] * RAY, q.y + u[1] * RAY)])
        hits = [ray.intersection(road[j]) for j in tr.query(ray)]
        d = sorted(Point(q.x, q.y).distance(h) for h in hits if not h.is_empty)
        if any(x < df - TOL for x in d):                      # a road line between facade and tree: median or far side
            rows.append((tid, np.nan, df, "median") + NO_RAY); continue
        ray_end = (q.x, q.y, q.x + u[0] * d[0], q.y + u[1] * d[0]) if d else NO_RAY
        rows.append((tid, d[0] if d else np.nan, df, "ok" if d else "no_kerb") + ray_end)
    out = pd.DataFrame(rows, columns=["tree_id", "width_m", "facade_dist_m", "flag", "ray_x0", "ray_y0", "ray_x1", "ray_y1"])
    m = out.flag != "ok"
    out["strip_width_m"] = np.nan
    out.loc[m, "strip_width_m"] = [strip_width(Point(x, y), road, tr) for x, y in zip(X[m.values], Y[m.values])]
    out["width_m"] = out.width_m.round(2); out["strip_width_m"] = out.strip_width_m.round(2); out["facade_dist_m"] = out.facade_dist_m.round(2)
    out[["ray_x0", "ray_y0", "ray_x1", "ray_y1"]] = out[["ray_x0", "ray_y0", "ray_x1", "ray_y1"]].round(2)
    out["size_class"] = np.where(out.flag == "ok", size_class(out.width_m.fillna(0)), "check")
    out["pit_basis"] = np.where(out.size_class.isin(list(PIT_MIN_M2)), "class", "floor")
    out["pit_min_m2"] = out.size_class.map(PIT_MIN_M2).fillna(PIT_FLOOR_M2)
    out = t[["tree_id", "species", "is_plane", "street"]].merge(out, on="tree_id")
    ray = ["ray_x0", "ray_y0", "ray_x1", "ray_y1"]
    out = out[[c for c in out.columns if c not in ray + ["pit_min_m2", "pit_basis"]] + ray + ["pit_min_m2", "pit_basis"]]   # new columns last, earlier ones unchanged
    assert len(out) == len(t) and out.tree_id.is_unique
    out.to_csv(dest, index=False)
    print(f"{len(fac)} facade lines, {len(road)} road lines >= {MIN_KERB} m")
    print(out.flag.value_counts().to_dict())
    print("all trees:", out.size_class.value_counts().to_dict())
    print("planes:", out[out.is_plane].size_class.value_counts().to_dict())
    print(out[out.flag == "ok"].width_m.describe().round(2).to_dict())
    pl = out[out.is_plane & (out.flag != "ok")].copy()
    pl["strip_class"] = np.where(pl.strip_width_m.notna(), size_class(pl.strip_width_m.fillna(0)), "n/a")
    pl["meridiana"] = pl.street.str.contains("Meridiana")
    print("unmeasured planes, strip class:", pd.crosstab(pl.meridiana, pl.strip_class).to_dict("index"))
