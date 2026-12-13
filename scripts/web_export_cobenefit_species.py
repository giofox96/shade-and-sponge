"""Per-species co-benefit coefficients for the web app's report (user 1 Dec): python scripts/web_export_cobenefit_species.py [--data=<dir> ...]
Writes web/public/species/cobenefits.json = {species: [ap, pe, ppp, gymnosperm, vpa]} (ap/pe/ppp null when the species has no
allergen score; vpa = allergenic class 0-4 of Cariñanos & Marinangeli 2021, databases/traits/pollen_class_carinanos2021.csv,
species then genus match, null when neither; the report uses it in place of ap*pe*ppp, user 13 Dec), with the same lookup as scripts/cobenefits.py (Cariñanos et al. 2014; genus fallback only when the genus
has one value; Jucker et al. 2017 gymnosperm flag). Species: the palettes and today's street trees of every site under
web/public/data and of any extra --data dir (e.g. a checkout of the barri-data branch). Needs no raw data."""
import sys, json, glob, pathlib, math

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cobenefits import species_table, ROOT  # noqa: E402

dirs = [ROOT / "web/public/data"] + [pathlib.Path(a[7:]) for a in sys.argv[1:] if a.startswith("--data=")]
names = set()
for d in dirs:
    for f in glob.glob(str(d / "*" / "meta.json")):
        names |= {p["species"] for p in json.load(open(f, encoding="utf-8"))["palette"]}
    for f in glob.glob(str(d / "*" / "trees.json")):
        names |= set(json.load(open(f, encoding="utf-8"))["kept"]["species"])
dst = ROOT / "web/public/species/cobenefits.json"
if dst.exists():
    names |= set(json.load(open(dst, encoding="utf-8")))  # keep species of barris exported elsewhere (barri-data)
t = species_table(names)
import pandas as pd  # noqa: E402
v = pd.read_csv(ROOT / "databases/traits/pollen_class_carinanos2021.csv")
vs = dict(zip(v.species, v.vpa_class))
vg = dict(zip(v[v.match == "genus"].species.str.split().str[0], v[v.match == "genus"].vpa_class))
vpa = lambda s: vs.get(s, vg.get(s.split()[0]))  # noqa: E731
num = lambda v: None if v is None or (isinstance(v, float) and math.isnan(v)) else float(v)  # noqa: E731
out = {r.species: [num(r.ap), num(r.pe), num(r.ppp), bool(r.gymnosperm), num(vpa(r.species))] for r in t.itertuples()}
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(dst, len(out), "species,", sum(v[0] is not None for v in out.values()), "with an allergen score,",
      sum(v[4] is not None for v in out.values()), "with a class")
