"""Guard: the public web build must never carry real underground-service data. python scripts/check_public_data.py [dir ...]
Run by the Pages workflow on web/dist just before publishing (barri-data and the frozen releases included) and by the tests
on web/public/data. Exit 1 with the list of problems, else 0.

The real plans (ACEFAT eWise request 872551: Nedgia confidential, AGBAR exclusive use) stay on the owner's PC under
databases/*/raw/ (gitignored). The public app may only show the synthetic layer (scripts/synthetic_utilities.py) and the
per-spot flags computed from it. Checks:
1. no CAD/GIS/raster/document files (.dxf .dwg .pdf .shp .gpkg .tif .zip);
2. no text file carrying a marker of the raw plans or of files derived from them (the request number, the DXF layer names,
   the RAW-DERIVED note of scripts/utilities_pdf.py / utilities_raster.py, their output names);
3. every utilities.geojson says SYNTHETIC and its site's meta.json marks the layer synthetic;
4. every per-spot utility flag comes from that synthetic layer: its count equals meta.json utilities.spots_flagged."""
import json, pathlib, sys

BAD_EXT = {".dxf", ".dwg", ".pdf", ".shp", ".gpkg", ".tif", ".tiff", ".zip"}
MARKERS = ["872551", "ACOMETIDA", "Canalizacion_Barna", "RAW-DERIVED", "never publish", "networks_pdf", "networks_raster",
           "GN_872551", "TF1_872551", "spots_utilities.csv"]
TEXT = {".json", ".geojson", ".js", ".html", ".css", ".csv", ".txt", ".md", ".svg"}


def check(root):
    root, bad = pathlib.Path(root), []
    for f in root.rglob("*"):
        if not f.is_file():
            continue
        if f.suffix.lower() in BAD_EXT:
            bad.append(f"{f}: file type not allowed in the public build")
        elif f.suffix.lower() in TEXT:
            t = f.read_text(encoding="utf-8", errors="ignore")
            bad += [f"{f}: contains '{m}'" for m in MARKERS if m in t]
    for u in root.rglob("utilities.geojson"):
        note = json.loads(u.read_text(encoding="utf-8")).get("note", "")
        meta = u.parent / "meta.json"
        syn = json.loads(meta.read_text(encoding="utf-8")).get("utilities", {}) if meta.exists() else {}
        if not note.startswith("SYNTHETIC") or syn.get("synthetic") is not True:
            bad.append(f"{u}: not marked SYNTHETIC in the file and in meta.json")
    for t in root.rglob("trees.json"):
        flags = json.loads(t.read_text(encoding="utf-8")).get("spots", {}).get("utility_conditional")
        if flags is None:
            continue
        meta = t.parent / "meta.json"
        syn = json.loads(meta.read_text(encoding="utf-8")).get("utilities", {}) if meta.exists() else {}
        if syn.get("synthetic") is not True or sum(flags) != syn.get("spots_flagged"):
            bad.append(f"{t}: utility flags ({sum(flags)}) do not come from the synthetic layer "
                       f"(meta: synthetic={syn.get('synthetic')}, spots_flagged={syn.get('spots_flagged')})")
    return bad


if __name__ == "__main__":
    dirs = sys.argv[1:] or ["web/public/data"]
    bad = [b for d in dirs for b in check(d)]
    print("\n".join(bad) if bad else f"public data check: OK ({', '.join(dirs)})")
    sys.exit(1 if bad else 0)
