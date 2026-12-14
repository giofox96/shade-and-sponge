#!/usr/bin/env bash
# Full thesis build: chapters -> numbered md -> docx (citeproc, Harvard) -> DesignCraft layout (PDF + IDML).
# Usage: DESIGNCRAFT_CLI=... bash thesis/layout/build.sh TEMPLATE.designcraft OUT_DIR
set -euo pipefail
TPL=$1; OUT=$2; B=${BUILD_DIR:-/tmp/thesis_build}; mkdir -p "$B"
python thesis/layout/number_refs.py "$B/body.md" thesis/0*.md thesis/A_*.md
# scenario codes in table cells get the slides' colour code (Giovanni 9 Dec): mark them here, colour them in build_layout
python - "$B/body.md" <<'P'
import re, sys
p = sys.argv[1]; code = re.compile(r"(?<![\w-])(S1-2004|S1[abc]|S0)(?![\w-])")
lines = [code.sub("⟪\\1⟫", l) if l.startswith("|") else l for l in open(p, encoding="utf-8").read().split("\n")]
open(p, "w", encoding="utf-8").write("\n".join(lines))
P
# references go before the appendices (the first "# Appendix" heading), else at the end
python - "$B/body.md" <<'P'
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read(); refs = "# References {.unnumbered}\n\n::: {#refs}\n:::\n\n"
i = s.find("\n# Appendix")
s = s[:i + 1] + refs + s[i + 1:] if i >= 0 else s + "\n\n" + refs
open(p, "w", encoding="utf-8").write(s)
P
pandoc "$B/body.md" --citeproc --bibliography thesis/references.bib --csl thesis/harvard-cite-them-right.csl \
  --resource-path=thesis -t docx -o "$B/body.docx"
# list indents: pandoc's 0.5 in per level is too deep for the layout (Giovanni 8 Dec); use 12 pt + 12 pt per level
python - "$B/body.docx" <<'P'
import re, sys, zipfile, shutil
src = sys.argv[1]; tmp = src + ".tmp"
with zipfile.ZipFile(src) as z, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist():
        d = z.read(i.filename)
        if i.filename == "word/numbering.xml":
            s = d.decode()
            s = re.sub(r'<w:lvl w:ilvl="(\d)"(.*?)<w:ind w:left="\d+" w:hanging="\d+"\s*/>',
                       lambda m: f'<w:lvl w:ilvl="{m[1]}"{m[2]}<w:ind w:left="{240 * (int(m[1]) + 1)}" w:hanging="200"/>',
                       s, flags=re.S)
            d = s.encode()
        o.writestr(i, d)
shutil.move(tmp, src)
P
python thesis/layout/build_layout.py "$TPL" "$B/body.docx" "$OUT" "$B/body.md"
