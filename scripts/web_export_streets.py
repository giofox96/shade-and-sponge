"""Street name of every street tree, for the report's map labels (user 1 Dec): python scripts/web_export_streets.py [--data=<dir>]
The street is the city inventory's address without the number (`street` of the LiDAR tree tables: exchange/to_gh/
porta_trees_lidar.csv and databases/barcelona/barris/<slug>/trees_lidar.csv, from arbrat-viari, Open Data BCN, CC BY 4.0).
Writes <site>/streets.json next to each site's trees.json: {names: [...], positions: [i, ...], kept: [i, ...]} with the index
of each tree's street in names (-1 if unknown), in the order of trees.json. Run after python -m shade_sponge.web_export, and on
the barri-data branch after a barri export (--data=<checkout of barri-data>). Needs no raw data."""
import sys, json, glob, pathlib, pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = next((pathlib.Path(a[7:]) for a in sys.argv[1:] if a.startswith("--data=")), ROOT / "web/public/data")


def table(site):
    if site.startswith("porta"):
        return ROOT / "exchange/to_gh/porta_trees_lidar.csv"
    return ROOT / "databases/barcelona/barris" / site.removesuffix("-barcelona") / "trees_lidar.csv"


for f in sorted(glob.glob(str(DATA / "*" / "trees.json"))):
    site = pathlib.Path(f).parent.name
    src = table(site)
    if not src.exists():
        print(site, "no tree table, skipped")
        continue
    st = pd.read_csv(src, usecols=["tree_id", "street"]).dropna().drop_duplicates("tree_id")
    street = dict(zip(st.tree_id.astype(str), st.street.str.strip()))
    t = json.load(open(f, encoding="utf-8"))
    names = sorted(set(street.values()))
    ix = {n: k for k, n in enumerate(names)}
    out = {"names": names, **{k: [ix.get(street.get(str(i)), -1) for i in t[k]["tree_id"]] for k in ("positions", "kept")}}
    json.dump(out, open(pathlib.Path(f).with_name("streets.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    miss = sum(v < 0 for k in ("positions", "kept") for v in out[k])
    print(site, len(names), "streets,", miss, "trees without one")
