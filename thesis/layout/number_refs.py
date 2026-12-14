"""Number tables and figures per chapter and resolve @tbl:/@fig: references.

Usage: python thesis/layout/number_refs.py OUT.md thesis/02_*.md thesis/03_*.md ...
Chapter number = the file name's numeric prefix; it also numbers the #, ## and ### headings. Labels:
  table caption  ": Caption text {#tbl:name}"
  figure         "![Caption text](path){#fig:name}"
  reference      "@tbl:name" / "@fig:name"  ->  "Table 3.1" / "Figure 3.1"
"""
import json
import re
import sys
from pathlib import Path

TBL = re.compile(r"^: (.*?)[ \t]*\{#tbl:([\w-]+)\}[ \t]*$", re.M)
FIG = re.compile(r"!\[(.*?)\]\(([^)]*)\)\{#fig:([\w-]+)\}")
REF = re.compile(r"@(tbl|fig|sec):([\w-]+)")


def main(out, files):
    labels, texts = {}, []
    for f in files:
        m0 = re.match(r"(\d+)", Path(f).name)
        ch = int(m0.group(1)) if m0 else Path(f).name[0]  # appendix files: A_*.md -> "A.1"
        s = re.sub(r"<!--.*?-->", "", Path(f).read_text(encoding="utf-8"), flags=re.S)
        for kind, rx in (("tbl", TBL), ("fig", FIG)):
            for n, m in enumerate(rx.finditer(s), 1):
                labels[(kind, m.group(m.lastindex))] = f"{ch}.{n}"
        s = TBL.sub(lambda m: f": Table {labels[('tbl', m.group(2))]}. {m.group(1)}", s)
        s = FIG.sub(lambda m: f"![Figure {labels[('fig', m.group(3))]}. {m.group(1)}]({m.group(2)})", s)
        if isinstance(ch, int) and ch:  # chapter and section numbers in the headings (Giovanni 9 Dec): "3 Title", "3.5 Title", "3.5.2 Title"
            n = [ch, 0, 0]

            def num(m):
                lv = len(m.group(1))
                if lv > 1:
                    n[lv - 1] += 1
                    n[lv:] = [0] * (3 - lv)
                k = re.search(r"\{#sec:([\w-]+)\}", m.group(2))
                if k:
                    labels[("sec", k.group(1))] = ".".join(map(str, n[:lv]))
                return f"{m.group(1)} {'.'.join(map(str, n[:lv]))}  {m.group(2)}"
            s = re.sub(r"^(#{1,3}) (?!.*\{\.unnumbered\})(.*)$", num, s, flags=re.M)
        texts.append(re.sub(r"\s*\{#sec:[\w-]+\}", "", s).strip())
    out_text = "\n\n".join(texts) + "\n"
    missing = sorted({m.group(0) for m in REF.finditer(out_text) if (m.group(1), m.group(2)) not in labels})
    if missing:
        sys.exit(f"unknown labels: {missing}")
    name = {"tbl": "Table", "fig": "Figure", "sec": "Section"}
    out_text = REF.sub(lambda m: f"{name[m.group(1)]} {labels[(m.group(1), m.group(2))]}", out_text)
    Path(out).write_text(out_text, encoding="utf-8")
    # short titles for the list of tables and figures (Giovanni 9 Dec): OUT_list.json, "Figure 3.1." -> short title
    short = json.loads((Path(__file__).parent / "list_titles.json").read_text(encoding="utf-8"))
    Path(out).with_name(Path(out).stem + "_list.json").write_text(json.dumps(
        {f"{name[k]} {v}.": short[f"{k}:{i}"] for (k, i), v in labels.items() if f"{k}:{i}" in short},
        ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
