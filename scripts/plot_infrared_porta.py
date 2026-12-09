"""Slide maps of the Infrared UTCI run over Porta (scripts/infrared_utci_porta.py --run): today, city practice (S1b) and the
method side by side on one fixed scale, and the difference method minus city practice.
Inputs: exchange/to_gh/infrared_utci_porta_<S0|S1b|method>.csv, databases/barcelona/infrared_utci_porta.csv, Porta outline.
Outputs: notes/figures/infrared_utci_porta.png (three maps), infrared_utci_porta_plan.png (four, with the city's plan S1c), notes/figures/infrared_utci_porta_diff.png (difference).
Run from the repo root: python scripts/plot_infrared_porta.py"""
from decimal import Decimal, ROUND_HALF_UP
import glob, json, pathlib, numpy as np, pandas as pd, geopandas as gpd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

ROOT = pathlib.Path(__file__).resolve().parents[1]
for f in glob.glob(str(ROOT / "thesis_layout/Document Fonts/IBMPlexSans-*.ttf")):
    font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = ["IBM Plex Sans", "DejaVu Sans"]
BG, INK, MUTED = "#F2F0EA", "#2A2622", "#665E4F"
HEAT = LinearSegmentedColormap.from_list("heat", ["#283F66", "#5E8F8A", "#9DB596", "#D9B871", "#8C6A24", "#663825"])
DIV = LinearSegmentedColormap.from_list("div", ["#283F66", "#F2F0EA", "#663825"])
EX, DB = ROOT / "exchange", ROOT / "databases/barcelona"
o = json.load(open(EX / "site_origin.json"))
NAMES = {"S0": "Today", "S1b": "City practice (S1b)", "method": "Method (balanced)"}
LO, HI = 24.0, 34.0                                          # fixed scale, °C (1st–99th percentile of the three runs)


def grid(name):
    d = pd.read_csv(EX / f"to_gh/infrared_utci_porta_{name}.csv")
    i, j = (d.x - d.x.min()).round().astype(int), (d.y - d.y.min()).round().astype(int)
    g = np.full((j.max() + 1, i.max() + 1), np.nan)
    g[j, i] = d.utci
    return g, (d.x.min() - 0.5, d.x.max() + 0.5, d.y.min() - 0.5, d.y.max() + 0.5)


b = pd.read_csv(DB / "raw/BarcelonaCiutat_Barris.csv")
porta = gpd.GeoSeries.from_wkt(b[b.nom_barri == "Porta"].geometria_etrs89, crs=25831).translate(-o["origin_x"], -o["origin_y"])
s = pd.read_csv(DB / "infrared_utci_porta.csv").set_index("layout")
G = {k: grid(k) for k in NAMES}

def panels(names, out):
    fig, ax = plt.subplots(1, len(names), figsize=(5 * len(names), 5.6), facecolor=BG)
    for a, (k, label) in zip(ax, names.items()):
        g, ext = G[k]
        im = a.imshow(g, origin="lower", extent=ext, cmap=HEAT, vmin=LO, vmax=HI, interpolation="nearest")
        porta.boundary.plot(ax=a, color=INK, lw=0.8)
        v = Decimal(str(s.loc[k, "utci_mean"])).quantize(Decimal("0.01"), ROUND_HALF_UP)   # 28.525 -> 28.53, as in the text
        a.set_title(f"{label}\nmean near the planes {v} °C",
                    fontsize=11, color=INK, loc="left")
        a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("#C9C4B8"); [sp.set_visible(False) for sp in a.spines.values()]   # grey = buildings
    cb = fig.colorbar(im, ax=ax, orientation="horizontal", fraction=0.04, pad=0.03, aspect=50)
    cb.set_label("UTCI, mean 12–17 h CEST, 15 July (°C)", color=INK)
    fig.savefig(ROOT / f"notes/figures/{out}.png", dpi=200, facecolor=BG, bbox_inches="tight")


panels(NAMES, "infrared_utci_porta")
if "S1c" in s.index:                         # four maps with the city's plan (S1c, all 832 positions), for the final deck and thesis
    G["S1c"] = grid("S1c")
    panels({"S0": NAMES["S0"], "S1b": NAMES["S1b"], "S1c": "City plan (S1c)", "method": NAMES["method"]}, "infrared_utci_porta_plan")

def near_mean(name, ids):
    """Mean UTCI of the cells within 4 m of the given plane positions (the run's NEAR_M), from the per-cell export."""
    from scipy.spatial import cKDTree
    d = pd.read_csv(EX / f"to_gh/infrared_utci_porta_{name}.csv")
    L = pd.read_csv(sorted(glob.glob(str(EX / "to_gh/layouts_tool_v0_barcelona_sizeexact_trunkTERCERA_2*.csv")))[-1])
    P = L[(L.scenario == "S0_current") & L.tree_id.isin(ids)][["x", "y"]].values
    idx = np.unique(np.concatenate([np.asarray(i, dtype=int) for i in cKDTree(d[["x", "y"]].values).query_ball_point(P, 4.0)]))
    return float(d.utci.values[idx].mean())


def diff(a_, b_, title, out, ids=None):
    (g1, ext), (g0, _) = grid(a_), grid(b_)
    h, w = min(g1.shape[0], g0.shape[0]), min(g1.shape[1], g0.shape[1])
    d = g1[:h, :w] - g0[:h, :w]
    fig, a = plt.subplots(figsize=(7.5, 7.5), facecolor=BG)
    im = a.imshow(d, origin="lower", extent=(ext[0], ext[0] + w, ext[2], ext[2] + h), cmap=DIV, norm=TwoSlopeNorm(0, -1.5, 1.5),
                  interpolation="nearest")
    porta.boundary.plot(ax=a, color=INK, lw=0.8)
    a.set_axis_off()
    dm = near_mean(a_, ids) - near_mean(b_, ids) if ids is not None else s.loc[a_, "utci_mean"] - s.loc[b_, "utci_mean"]
    a.set_title(f"{title}: {dm:+.2f} °C near the planes", fontsize=12, color=INK, loc="left")
    cb = fig.colorbar(im, ax=a, orientation="horizontal", fraction=0.04, pad=0.02)
    cb.set_label("UTCI difference (°C): blue = cooler with the method", color=INK)
    fig.savefig(ROOT / f"notes/figures/{out}.png", dpi=200, facecolor=BG, bbox_inches="tight")


diff("method", "S1b", "Method minus city practice", "infrared_utci_porta_diff")
if {"S1c", "method_plan"} <= set(s.index):   # the city's plan vs the method on the plan's 513 positions, same diversity
    plan_ids = pd.read_csv(DB / "raw/parcs_jardins/porta_plan_planes.csv").tree_id
    diff("method_plan", "S1c", "Method minus the city's plan (same 513 positions)", "infrared_utci_porta_diff_plan", plan_ids)
if {"S1c", "method_plan"} <= set(s.index):   # slide grid (Giovanni 9 Dec): maps on top, method minus each scenario below
    import infrared_grid_fig as F

    def r2(v):
        return str(Decimal(str(v)).quantize(Decimal("0.01"), ROUND_HALF_UP)).replace("-", "−")

    def sub(a_, b_):
        (g1, ext), (g0, _) = grid(a_), grid(b_)
        h, w = min(g1.shape[0], g0.shape[0]), min(g1.shape[1], g0.shape[1])
        return g1[:h, :w] - g0[:h, :w], (ext[0], ext[0] + w, ext[2], ext[2] + h)

    top = [(*G[k], f"{lab}\nmean near the planes {r2(s.loc[k, 'utci_mean'])} °C") for k, lab in
           (("S0", "Today"), ("S1b", "City practice (S1b)"), ("S1c", "City plan (S1c)"), ("method", "Method (balanced)"))]
    dp = round(near_mean("method_plan", plan_ids) - near_mean("S1c", plan_ids), 2)
    bottom = [(*sub("method", "S0"), f"Method minus today\n{'+' if s.loc['method', 'utci_mean'] > s.loc['S0', 'utci_mean'] else ''}"
               f"{r2(round(s.loc['method', 'utci_mean'] - s.loc['S0', 'utci_mean'], 3))} °C near the planes"),
              (*sub("method", "S1b"), f"Method minus city practice\n{r2(round(s.loc['method', 'utci_mean'] - s.loc['S1b', 'utci_mean'], 3))} °C near the planes"),
              (*sub("method_plan", "S1c"), f"Method minus city plan\n{r2(dp)} °C near its 513 positions")]
    cell = F.draw(top, bottom, porta, (HEAT, LO, HI, DIV, 1.0), ROOT / "notes/figures/infrared_utci_porta_grid.png", BG, INK)
    print("empty cell (figure fractions x0, y0, x1, y1):", cell)
print(s.to_string())
