"""Infrared City UTCI over the whole of Porta for three layouts of the planes: today (S0), city practice (S1b_obs_0) and the
method (balanced S4_s0.50_w0.25_r0.25), Barcelona palette, exact sizing, TERCERA traits (the reference run).
Same day, hours and weather as scripts/infrared_backtest.py (15 July, TMYx El Prat); same geometry rules: buildings of the
1:1000 map with LiDAR heights, street trees with LiDAR crowns (kept trees as measured, layout trees from the layouts export).
Metric: mean UTCI over the ground cells within NEAR_M of the plane positions, outside building footprints; also the share
of those cells above 32 °C (UTCI "strong heat stress").
ASSUMPTION: run polygon = Porta's site grid bounds; trees passed as genus + height + crown diameter (model default canopy).

Hours: Infrared start 10 / end 15 = the six EPW records of 12–17 h CEST, the Ladybug window (see infrared_utci_andreu_nin.py).
Default = free cost preview only. `--run` bills tokens and writes databases/barcelona/infrared_utci_porta.csv and, per
layout, exchange/to_gh/infrared_utci_porta_<layout>.csv (x, y, z local, UTCI) for a coloured mesh in Rhino
(exchange/gh_scripts/utci_mesh.py).
Run on the PC (INFRARED_API_KEY, infrared_sdk, the EPW): python scripts/infrared_utci_porta.py [--run]"""
import glob, json, math, os, sys
from pathlib import Path

import numpy as np
import pandas as pd
import shapely
import shapely.ops
from shapely.geometry import Point

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from shade_sponge.site import DB, EX, load_site, trees_porta  # noqa: E402
import infrared_backtest as ib  # noqa: E402  (buildings_of, the EPW, the solid extrusion and the run frame)

LAYOUTS = {"S0": "S0_current", "S1b": "S1b_obs_0", "method": "S4_s0.50_w0.25_r0.25", "S1c": "S1c_plan", "method_plan": "S4_plan"}
# method on the plan's own positions, same diversity as the plan (9.7 effective species), from the S1c tool run (25 Nov):
# python -m shade_sponge porta --palette=barcelona --size=exact --trunk=TERCERA --diversity=9.7 --plan=<plan csv>
PLAN_RUN = "to_gh/layouts_tool_v0_barcelona_div9.7_sizeexact_trunkTERCERA_replporta_plan_planes_2*.csv"
PLAN = DB / "raw/parcs_jardins/porta_plan_planes.csv"    # scripts/s1c_plan.py; S1c is skipped where it is missing
NEAR_M, HOT = 4.0, 32.0


def main():
    from infrared_sdk import InfraredClient, parse_epw
    from infrared_sdk.analyses.types import AnalysesName, UtciModelBaseRequest, UtciModelRequest
    from infrared_sdk.models import Location, TimePeriod
    key = os.environ.get("INFRARED_API_KEY")
    if not key:
        import winreg
        key = winreg.QueryValueEx(winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment"), "INFRARED_API_KEY")[0]
    client = InfraredClient(api_key=key)
    window = TimePeriod(start_month=7, start_day=15, start_hour=10, end_month=7, end_day=15, end_hour=15)   # as infrared_backtest
    rows_epw = parse_epw(str(ib.EPW))
    site = load_site("porta")
    H, W = site.domain.shape
    x0, y1 = site.x0, site.y1
    x1, y0 = x0 + W * site.res, y1 - H * site.res
    o = json.load(open(EX / "site_origin.json"))
    lay_file = sorted(glob.glob(str(EX / "to_gh/layouts_tool_v0_barcelona_sizeexact_trunkTERCERA_2*.csv")))[-1]
    print("layouts:", lay_file, flush=True)
    L = pd.read_csv(lay_file)
    L["x"], L["y"] = L.x + o["origin_x"], L.y + o["origin_y"]
    n_removed = 0
    if PLAN.exists():   # S1c: the city's own plan (Parcs i Jardins, confidential, raw/ only): its 513 planes as planned, the rest as today
        from shade_sponge import layout
        gone = layout.removed(site.trees, PLAN)
        pos_c = site.trees[gone].reset_index(drop=True)
        pal = layout.palette(site, "barcelona", "TERCERA", gone)
        pal_c, ch, rm = layout.plan_layout(pos_c, pal, PLAN, "TERCERA")
        new = pd.DataFrame(dict(tree_id=pos_c.tree_id, x=pos_c.x, y=pos_c.y, species=pal_c.species.values[ch],
                                height_m=pal_c.height_m.values[ch], crown_diam_m=pal_c.crown_diam_m.values[ch]))[~rm]
        s0 = L[(L.scenario == "S0_current") & ~L.tree_id.isin(pos_c.tree_id)]
        L = pd.concat([L, pd.concat([s0, new]).assign(scenario="S1c_plan")], ignore_index=True)
        n_removed = int(rm.sum())
        M = pd.read_csv(sorted(glob.glob(str(EX / PLAN_RUN)))[-1])
        M = M[M.scenario == "S4_s0.50_w0.25_r0.25"].assign(x=lambda d: d.x + o["origin_x"], y=lambda d: d.y + o["origin_y"])
        assert set(M.tree_id) == set(pos_c.tree_id), "plan run positions differ from the plan"
        L = pd.concat([L, pd.concat([s0, M]).assign(scenario="S4_plan")], ignore_index=True)
    t = trees_porta()
    kept = t[(t.flag == "ok") & ~t.tree_id.isin(L.tree_id)][["x", "y", "sp", "height_m", "crown_diam_m"]]
    bld = ib.buildings_of("porta")
    bld = bld[bld.intersects(shapely.box(x0, y0, x1, y1))].explode(index_parts=False)
    ring = [ib.to_wgs.transform(x, y) for x, y in [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]]
    lon0, lat0 = ring[0]

    def run_xy(x, y):
        lon, lat = ib.to_wgs.transform(x, y)
        return (np.radians(np.subtract(lon, lon0)) * ib.R * math.cos(math.radians(lat0)), np.radians(np.subtract(lat, lat0)) * ib.R)

    from shapely.geometry import Polygon
    from shapely.geometry.polygon import orient

    def extrude(poly, h):                                   # closed solid, as scripts/infrared_backtest.py
        pl = orient(Polygon([run_xy(*c) for c in list(poly.exterior.coords)[:-1]]), 1.0)
        rg = list(pl.exterior.coords)[:-1]
        slot, n = {q: i for i, q in enumerate(rg)}, len(rg)
        xyz = [c for z in (0.0, h) for x, y in rg for c in (x, y, z)]
        idx = []
        for tri in shapely.constrained_delaunay_triangles(pl).geoms:
            a, b_, c = [slot[q] for q in list(tri.exterior.coords)[:3]]
            (xa, ya), (xb, yb), (xc, yc) = rg[a], rg[b_], rg[c]
            if (xb - xa) * (yc - ya) - (xc - xa) * (yb - ya) < 0:
                b_, c = c, b_
            idx += [n + a, n + b_, n + c, a, c, b_]
        for i in range(n):
            j = (i + 1) % n
            idx += [i, j, n + j, i, n + j, n + i]
        return {"coordinates": xyz, "indices": idx}

    buildings = {f"b{i}": extrude(g, float(h)) for i, (g, h) in enumerate(zip(bld.geometry, bld.height_m))
                 if h and h > 0 and g.is_valid and g.geom_type == "Polygon"}
    polygon = {"type": "Polygon", "coordinates": [[list(q) for q in ring]]}
    lc = ib.to_wgs.transform((x0 + x1) / 2, (y0 + y1) / 2)
    req = UtciModelRequest.from_weatherfile_payload(
        payload=UtciModelBaseRequest(analysis_type=AnalysesName.thermal_comfort_index),
        location=Location(latitude=lc[1], longitude=lc[0]), time_period=window, weather_data=rows_epw)
    pos = L[L.scenario == "S0_current"]
    near = shapely.union_all([Point(x, y).buffer(NEAR_M) for x, y in zip(pos.x, pos.y)]).difference(shapely.union_all(bld.geometry.values))
    total = 0
    only = [a.split("=")[1] for a in sys.argv if a.startswith("--only=")]   # e.g. --only=S1b,method: rerun some layouts only
    old = pd.read_csv(DB / "infrared_utci_porta.csv") if only and (DB / "infrared_utci_porta.csv").exists() else pd.DataFrame()
    out = old[~old.layout.isin(only[0].split(","))].to_dict("records") if len(old) else []
    for name, sc in LAYOUTS.items():
        if only and name not in only[0].split(","):
            continue
        new = L[L.scenario == sc][["x", "y", "species", "height_m", "crown_diam_m"]].rename(columns={"species": "sp"})
        if new.empty:
            continue                                         # S1c without the plan file
        assert len(new) == len(pos) - (n_removed if sc == "S1c_plan" else 0) and new.height_m.gt(0).all(), f"{sc}: {len(new)} of {len(pos)} positions with a tree in {lay_file}" 
        trees = pd.concat([kept, new], ignore_index=True)
        veg = {f"t{i}": {"type": "Feature", "geometry": {"type": "Point", "coordinates": list(ib.to_wgs.transform(r.x, r.y))},
                         "properties": {"genus": r.sp.split()[0].lower(), "height": float(r.height_m), "crownDiameter": float(r.crown_diam_m)}}
               for i, r in enumerate(trees.itertuples()) if r.height_m > 0 and r.crown_diam_m > 0}
        pv = client.preview_area(polygon, payload=req, buildings=buildings, vegetation=veg)
        total += pv.estimated_cost_tokens
        print(f"{name}: {x1 - x0:.0f} x {y1 - y0:.0f} m, {len(buildings)} buildings, {len(veg)} trees, tiles {pv.tile_count}, "
              f"jobs {pv.would_bill_jobs}, cost {pv.estimated_cost_tokens} tokens", flush=True)
        if "--run" not in sys.argv:
            continue
        grid = client.run_area_and_wait(req, polygon, buildings=buildings, vegetation=veg).physical_grid()
        near_run = shapely.ops.transform(lambda x, y, z=None: run_xy(x, y), near)       # 1 m cells, row 0 = south
        jj, ii = np.mgrid[0:grid.shape[0], 0:grid.shape[1]]
        inside = shapely.contains_xy(near_run, ii.ravel() + 0.5, jj.ravel() + 0.5).reshape(grid.shape)
        v = grid[inside & np.isfinite(grid)]
        out.append(dict(layout=name, scenario=sc, n_cells=len(v), utci_mean=float(np.mean(v)), share_above_32=float(np.mean(v > HOT))))
        # whole grid for Rhino: cell centres in the Grasshopper local frame (site_origin.json), ground z from the site DTM, UTCI °C;
        # NaN cells and building footprints left out. The run frame is metres east/north of the polygon's SW corner, so a cell
        # centre is (x0 + i + 0.5, y0 + j + 0.5) in EPSG:25831 (< 0.1 m distortion over 1 km)
        cx, cy = x0 + ii + 0.5, y0 + jj + 0.5
        ok = np.isfinite(grid) & ~shapely.contains_xy(shapely.union_all(bld.geometry.values), cx, cy)
        r_ = ((site.y1 - cy[ok]) / site.res).astype(int).clip(0, H - 1)
        c_ = ((cx[ok] - site.x0) / site.res).astype(int).clip(0, W - 1)
        pd.DataFrame(dict(x=(cx[ok] - o["origin_x"]).round(2), y=(cy[ok] - o["origin_y"]).round(2), z=site.dtm[r_, c_].round(2),
                          utci=grid[ok].round(2))).to_csv(EX / f"to_gh/infrared_utci_porta_{name}.csv", index=False)
        print(f"   mean UTCI near the planes: {out[-1]['utci_mean']:.2f} C; above {HOT:.0f} C: {100 * out[-1]['share_above_32']:.1f}%", flush=True)
    print(f"total preview cost: {total} tokens")
    if out:
        pd.DataFrame(out).round(3).to_csv(DB / "infrared_utci_porta.csv", index=False)


if __name__ == "__main__":
    main()
