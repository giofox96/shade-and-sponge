"""Guard: the public web app must never carry the real underground-utility plans (eWise request 872551: Nedgia, Telefónica,
Aigües de Barcelona, Endesa, ONO, BCASA, city; confidential, "raw geometry never public") or other restricted raw data.
Only the SYNTHETIC layer (scripts/synthetic_utilities.py, drawn from aggregates in databases/barcelona/utility_params.json)
may be published. Fails (exit 1) if, under the folder checked:
  - a utilities.geojson does not carry the synthetic note written by scripts/synthetic_utilities.py, or a meta.json
    `utilities` entry is not marked synthetic;
  - any file name looks like the raw plans or their derivatives (eWise request number, DXF, networks_pdf/raster, PRIVATE)
    or like the Parcs i Jardins per-tree data;
and, with --repo, if git tracks any file under databases/*/raw/ or with such a name.
Run: python scripts/check_public_data.py [folder, default web/public/data] [--repo]. Used by .github/workflows/pages.yml
on the built site (web/dist, barri-data included) before publishing, and by ci.yml."""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAD_NAME = re.compile(r"872551|ewise|\.dxf$|networks_(pdf|raster)|private|parcs_jardins|^porta_plan_planes|\.xlsx$", re.I)
SYNTH = "SYNTHETIC"


def check_folder(d):
    errs = []
    for f in d.rglob("*"):
        if f.is_file() and BAD_NAME.search(f.name):
            errs.append(f"restricted-looking file name: {f}")
    for f in d.rglob("utilities.geojson"):
        note = json.loads(f.read_text(encoding="utf-8")).get("note", "")
        if not note.startswith(SYNTH):
            errs.append(f"{f}: no '{SYNTH}' note, so it may be the real plans (only scripts/synthetic_utilities.py output is public)")
    for f in d.rglob("meta.json"):
        u = json.loads(f.read_text(encoding="utf-8")).get("utilities")
        if u is not None and u.get("synthetic") is not True:
            errs.append(f"{f}: utilities entry not marked synthetic")
    return errs


def check_repo():
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    return [f"tracked restricted file: {f}" for f in files
            if f and (re.match(r"databases/[^/]+/raw/", f) or BAD_NAME.search(f.rsplit("/", 1)[-1]))]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    d = pathlib.Path(args[0]) if args else ROOT / "web/public/data"
    errs = check_folder(d) + (check_repo() if "--repo" in sys.argv else [])
    print("\n".join(errs) or f"ok: {d} carries no real utility plans or restricted raw data")
    sys.exit(1 if errs else 0)
