# barri-data

Data-only branch: web exports of the Barcelona-palette barris (`python -m shade_sponge.web_export`), one folder per barri,
`<slug>-barcelona/`. Not merged into `main`, so the ~340 MB stay out of its history. The Pages workflow
(`.github/workflows/pages.yml` on `main`) copies these folders into `web/public/data/` before building.
Re-runs replace this branch with a single new commit (force push), so old versions do not pile up.
The app's picker links every folder of this branch (`scripts/make_barris_web.py` on `main`). 69 barris since 10 Dec 2026 (la Barceloneta added); the three without plane trees (Ciutat Meridiana, la Clota, Torre Baró) have no export.
