"""The public web data never carries real underground-service data (scripts/check_public_data.py)."""
import json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_public_data import check  # noqa: E402


def test_committed_web_data_is_clean():
    assert check(ROOT / "web/public/data") == []


def test_guard_catches_leaks(tmp_path):
    d = tmp_path / "site"
    d.mkdir()
    (d / "plan.dxf").write_text("0\nSECTION")
    (d / "utilities.geojson").write_text(json.dumps({"type": "FeatureCollection", "note": "from GN_872551", "features": []}))
    (d / "meta.json").write_text(json.dumps({"utilities": {"synthetic": True, "spots_flagged": 1}}))
    (d / "trees.json").write_text(json.dumps({"spots": {"utility_conditional": [1, 1, 0]}}))
    bad = " ".join(check(tmp_path))
    assert "plan.dxf" in bad and "872551" in bad and "not marked SYNTHETIC" in bad and "do not come from the synthetic" in bad


def test_export_reads_only_synthetic_flags():
    src = (ROOT / "shade_sponge/web_export.py").read_text(encoding="utf-8")
    assert '_spots_utilities.csv"' not in src and "_spots_utilities_synthetic.csv" in src
