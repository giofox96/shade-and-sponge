"""Lay out thesis chapters in DesignCraft on the IAAC A4 template, in the project's identity.

Usage:
  python thesis/layout/number_refs.py build/body.md thesis/02_*.md thesis/03_*.md ...
  pandoc build/body.md -f markdown-citations -t docx -o build/body.docx
  DESIGNCRAFT_CLI=path/to/designcraft-cli python thesis/layout/build_layout.py TEMPLATE.designcraft build/body.docx OUT_DIR [build/body.md]

TEMPLATE is the IAAC "A4 - Activity Report.indd" saved once as .designcraft (file.open + --save).
Fonts (IBM Plex Sans, OFL) must sit in a "Document Fonts" folder next to TEMPLATE.
They must also be installed for the PDF export (e.g. ~/.local/share/fonts + fc-cache), else it falls back to Source Sans.
Build with DesignCraft 0.21.0 (commit d9eba17ef~1): 0.22 reflows the text and moves tables.
Writes OUT_DIR/thesis_layout.{designcraft,pdf,idml}.
DesignCraft drops the images of a placed .docx, so with body.md given each figure that exists under thesis/
is placed again as an anchored graphic, one column wide, above its "Figure X.Y." caption.
"""
import json
import re
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

DC = os.environ.get("DESIGNCRAFT_CLI", "designcraft-cli")
TITLE = "Shade\nand Sponge"
SUBTITLE = ("A computational method for choosing street-tree replacements "
            "that keep shade and rain interception in Barcelona")
CREDITS = ("Giovanni Carlo Volpe\nSupervisor: Angelos Chronis\n"
           "MaCAD - Master in Advanced Computation\nfor Architecture & Design\n2025 - 2026")
# Web app palette (web/src styles)
SWATCHES = {"SS Green": "#3F663E", "SS Blue": "#283F66", "SS Terracotta": "#8A3E22",
            "SS Cream": "#F2F0EA", "SS Ink": "#2A2622", "SS Grey": "#A8A293", "SS Ochre": "#8C6A24",
            "SS Leaf": "#C9D9B4", "SS Sky": "#B9CDE6", "SS Sand": "#CFC6B4"}  # Leaf, Sky, Sand: cover title on the dark ground
AND_SIZE, AND_FILL = 28, "SS Grey"  # the "and" of the cover title
# scenario colour code of the talk decks (scripts/make_talk_decks.py): S0 ink, S1a grey, S1b blue, S1c ochre
SCENARIO_FILL = {"S0": "SS Ink", "S1a": "SS Grey", "S1b": "SS Blue", "S1c": "SS Ochre", "S1-2004": "SS Ink"}
MARGINS = {"top": 62, "bottom": 78, "inside": 78, "outside": 62}  # book: wider inside margin for the binding
COLS, GUTTER = 1, 0  # one column (Giovanni 8 Dec): tables and figures at full text width
# Template object ids (IAAC A4 template): cover/back background frames and grey masks,
# IAAC pixel-art groups, cover title/subtitle/author stories and frames.
COVER_FILLS, PIXEL_ART, LOGOS, BACK_SPREAD = [259, 412, 743, 892], [263, 744], [413, 893], 13
BOTTOM = 841.89 - MARGINS["bottom"]
FRONT_PAGES = 4  # contents (2 pages) + list of tables/figures (2 pages, short titles)


def run(lines, inp, out):
    r = subprocess.run([DC, "script", "-", "--in", str(inp), "--keep-going", "--save", str(out)],
                       input="\n".join(lines) + "\n", capture_output=True, text=True, timeout=900)
    res = json.loads(r.stdout)["results"]
    for i, x in enumerate(res):
        if isinstance(x, dict) and "error" in x:
            print("ERR", i, lines[i][:80], x["error"])
    return res


def j(cmd, **p):
    return f"{cmd} {json.dumps(p)}"


def font(style, size, leading, fill):
    return {"fontFamily": "IBM Plex Sans", "fontStyle": style, "size": size,
            "leading": {"kind": "points", "value": leading}, "fill": fill}


def set_story(story, text, chars):
    return [j("story.setText", story=story, text=text),
            j("text.select", story=story, anchor=0, focus=len(text.encode())),
            j("style.paragraph.apply", name="[Basic Paragraph]", clearOverrides=True),  # keep covers out of the contents
            j("type.char", attrs=chars)]


def cover():
    """Front and back cover, "Notte" (Giovanni 13 Dec): full-bleed map on the ink ground, light title, white IAAC logo."""
    logo = str(Path("thesis/layout/iaac_logo_white.png").resolve())   # IAAC white logo (IAAC publication guidelines)
    L = set_story(2, TITLE, font("SemiBold", 64, 66, "SS Leaf"))
    i = TITLE.index("\n") + 1                                          # second line ("and Sponge") in the water colour
    L += [j("text.select", story=2, anchor=i, focus=len(TITLE.encode())), j("type.char", attrs={"fill": "SS Sky"}),
          # "and" smaller and neutral (Giovanni 14 Dec), so the two key words carry the title
          j("text.select", story=2, anchor=i, focus=i + 4), j("type.char", attrs={"size": AND_SIZE, "fill": AND_FILL}),
          j("transform.resize", ids=[260], **{"from": [32.598, 34.016, 548.504, 267.874], "to": [36, 36, 562, 190]}),
          j("transform.resize", ids=[262], **{"from": [32.598, 248.274, 380.094, 287.474], "to": [38, 196, 400, 262]})]
    L += set_story(4, SUBTITLE, font("Regular", 11.5, 16, "SS Cream")) + [j("type.para", attrs={"hyphenate": False})]
    L += [j("transform.resize", ids=[261], **{"from": [32.598, 580.492, 145.782, 599.692], "to": [38, 716, 330, 806]})]
    L += set_story(3, CREDITS, {**font("Regular", 8.5, 13, "SS Cream"), "fontFamily": "IBM Plex Mono"})
    L += [j("type.para", attrs={"spaceAfter": 0})]
    L += [j("object.fill", swatch="SS Ink", ids=COVER_FILLS), j("edit.clear", ids=PIXEL_ART + LOGOS),
          # cover art: Porta from above, planes replaced by the method, water paths (scripts/make_thesis_cover.py)
          j("file.place", path=str(Path("thesis/fig/cover_trees.png").resolve()), embed=True, spread=0, x=0, y=0, width=595.28),
          j("object.fit", mode="fitContentToFrame", ids=["$last.id"]),   # the image fills the page exactly (A4 art)
          j("object.arrange", to="front", ids=[260, 261, 262]), j("object.arrange", to="back", ids=[259]),
          j("file.place", path=logo, embed=True, spread=0, x=411, y=746.4, width=150),  # logo baseline = last credits baseline
          j("file.place", path=logo, embed=True, spread=BACK_SPREAD, x=(595.28 - 240) / 2, y=700, width=240)]
    return L


def setup(docx):
    L = [j("swatch.create", name=n, color=c) for n, c in SWATCHES.items()]
    span = {"spanColumns": {"kind": "span", "columns": 0}}
    L += [j("style.paragraph.edit", name="[Basic Paragraph]", para={"spaceAfter": 5},
            chars=font("Regular", 9, 13.5, "SS Ink")),
          j("style.paragraph.edit", name="H1", para={"startParagraph": "nextOddPage", "keepWithNext": 3, "spaceAfter": 30, "align": "left", **span},
            chars={**font("SemiBold", 28, 33, "SS Green"), "capitalization": "normal"}),
          j("style.paragraph.edit", name="H2", para={"spaceBefore": 16, "spaceAfter": 6, "keepWithNext": 3},
            chars={**font("SemiBold", 12.5, 16, "SS Blue"), "capitalization": "normal", "tracking": 0}),
          j("style.paragraph.edit", name="H3", para={"spaceBefore": 10, "spaceAfter": 4, "keepWithNext": 3},
            chars=font("Medium", 10.5, 14, "SS Terracotta"))]
    L.append(j("style.paragraph.create", name="Equation", basedOn="[Basic Paragraph]",
               para={"spaceBefore": 6, "spaceAfter": 8, "align": "center", "keepWithNext": 1},
               chars=font("Regular", 10, 14, "SS Ink")))
    for cap in ("Table Caption", "Figure Caption"):
        L.append(j("style.paragraph.create", name=cap, basedOn="[Basic Paragraph]",
                   para={"spaceBefore": 8, "spaceAfter": 4, **span, **({"keepWithNext": 2} if cap == "Table Caption" else {})},
                   chars=font("Medium", 8.5, 12, "SS Blue")))
    L += cover()  # after the style edits, which would reset its local type overrides; before the page changes
    n_old = 24  # template pages 1..24; page 0 = cover, last = back cover
    # parent "B-Folio": page number at the outer bottom corner of each text page (facing pages)
    yb = 841.89 - MARGINS["bottom"] / 2 - 6
    L.append(j("layout.parents.new", prefix="B", name="Folio", basedOn=None))
    for x0, align in ((MARGINS["outside"], "left"), (1190.55 - MARGINS["outside"] - 240, "right")):
        L += [j("frame.create", spread={"kind": "parent", "index": 1}, rect=[x0, yb, x0 + 240, yb + 14],
                content="text", text="\ue000"),
              j("text.select", story="$last.story", anchor=0, focus=3),
              j("type.char", attrs=font("Medium", 8.5, 12, "SS Green")),
              j("type.para", attrs={"align": align})]
    L += [j("layout.pages.delete", pages=list(range(1, n_old + 1))),
          j("layout.pages.insert", count=FRONT_PAGES + 2, after=0, parent=None),
          j("layout.marginsAndColumns", margins=MARGINS, columns=1),
          j("layout.marginsAndColumns", parent="A", margins=MARGINS, columns=1),
          j("frame.create", spread=1 + FRONT_PAGES // 2, rect=[MARGINS["outside"], MARGINS["top"], 595.28 - MARGINS["inside"], BOTTOM], content="text"),
          j("object.textFrameOptions", columns=COLS, gutter=GUTTER, ids=["$last.id"]),
          j("file.place", path=str(docx), frame="$-1.id", autoflow=True, styleConflicts="useExisting",
            styleMap={"Heading 1": "H1", "Heading 2": "H2", "Heading 3": "H3", "Normal": "[Basic Paragraph]",
                      "Body Text": "[Basic Paragraph]", "First Paragraph": "[Basic Paragraph]",
                      "Compact": "[Basic Paragraph]", "Block Text": "[Basic Paragraph]",
                      "Table Caption": "Table Caption", "Image Caption": "Figure Caption", "Equation": "Equation"}),
          j("style.character.edit", name="Verbatim Char",  # code spans: Plex Mono, not a fallback font
            chars={"fontFamily": "IBM Plex Mono", "fontStyle": "Regular", "size": 8.5}),
          "document.inspect {}"]
    return L


COL_W = (595.28 - MARGINS["inside"] - MARGINS["outside"] - GUTTER * (COLS - 1)) / COLS
FIG_MAX_H = 430  # pt
FIG_H = {"ch5_porta_planes.png": 340}  # smaller, to sit on the chapter's first page (Giovanni 16 Dec)
FIG = re.compile(r"!\[(Figure [\dA-Z]+\.\d+\.)(?:[^\[\]]|\[[^\]]*\])*\]\(([^)]+)\)")  # captions may hold [@citations]


PAPER = (242, 240, 234)


def even_margin(img, k=0.025):
    """A figure on the paper colour: crop to its content and give it the same margin on all four sides, k of its
    width (Giovanni 16 Dec: parts of some figures looked cut at the edge). Photos and screenshots stay as they are."""
    im = Image.open(img).convert("RGB")
    w, h = im.size
    px = im.load()
    if any(max(abs(a - b) for a, b in zip(px[x, y], PAPER)) > 3 for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))):
        return img, (w, h)
    diff = Image.eval(Image.merge("RGB", [c.point(lambda v, r=r: abs(v - r)) for c, r in zip(im.split(), PAPER)]).convert("L"),
                      lambda v: 255 if v > 8 else 0)
    box = diff.getbbox()
    if not box:
        return img, (w, h)
    c = im.crop(box)
    m = round(k * c.width)
    out = Image.new("RGB", (c.width + 2 * m, c.height + 2 * m), PAPER)
    out.paste(c, (m, m))
    dst = Path("/tmp/thesis_build/figpad") / ("m_" + img.name)
    dst.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst)
    return dst, out.size


def pad_to_width(img, w_new):
    """A figure narrower than the text: extend it left and right with its own edge colour, when both side edges are
    one even colour (Giovanni 16 Dec: maps fill the width, same colour on both sides). Else the figure stays as is."""
    im = Image.open(img).convert("RGB")
    w, h = im.size
    px = im.load()
    cols = [[px[x, y] for y in range(0, h, 4)] for x in (0, w - 1)]
    flat = [c for col in cols for c in col]
    ref = max(set(flat), key=flat.count)
    if sum(max(abs(a - b) for a, b in zip(c, ref)) <= 6 for c in flat) < 0.97 * len(flat):
        return img, (w, h)
    out = Image.new("RGB", (round(w_new), h), ref)
    out.paste(im, ((round(w_new) - w) // 2, 0))
    dst = Path("/tmp/thesis_build/figpad") / ("w_" + img.name)
    dst.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst)
    print("figure padded:", img.name, w, "->", round(w_new), "px")
    return dst, out.size


def figures(story, md, inp, out):
    """Re-insert the figures as anchored graphics above their captions, last first so offsets hold."""
    text = run([j("story.get", story=story)], inp, inp)[0]["text"].encode()
    L = []
    for tag, path in reversed(FIG.findall(Path(md).read_text(encoding="utf-8"))):
        img, pos = Path("thesis") / path, text.find(tag.encode())
        if not img.exists() or pos < 0:
            print("figure skipped:", tag, path)
            continue
        w, h = Image.open(img).size  # full text width, but never taller than FIG_MAX_H (a tall map must fit a page)
        max_h = 640 if "appB_" in path else FIG_H.get(img.name, FIG_MAX_H)  # species cards: one page each
        if "appB_" not in path:
            img, (w, h) = even_margin(img)
        if "appB_" not in path and max_h * w / h < COL_W - 1:
            img, (w, h) = pad_to_width(img, COL_W * h / max_h)
        L += [j("file.place", path=str(img.resolve()), embed=True, spread=0, x=-700, y=0, width=min(COL_W, max_h * w / h)),
              j("anchored.insert", ids=["$last.id"], story=story, pos=pos, position="aboveLine", align="center",  # centred (Giovanni 9 Dec)
                spaceAfter=4)]
    if L:
        run(L, inp, out)
    else:
        shutil.copy(inp, out)


def pages_of(ins):
    return [(sp["index"], p) for sp in ins["spreads"] for p in sp["pages"]]


def grow(path, story, g):
    """Add pages before the back cover, each with a threaded text frame, until the story fits (in place)."""
    while g.get("overset") is not None:
        n = run(["document.inspect {}"], path, path)[0]["pageCount"]
        if n > 400:
            sys.exit(f"text still overset at {n} pages: something cannot fit a page (offset {g['overset']})")
        k = 2 * max(1, g.get("oversetChars", 0) // 6000)  # ~3,000 characters a page; spare pages are trimmed at the end
        ins = run([j("layout.pages.insert", count=k, after=n - 2, parent="B-Folio"),
                   j("layout.marginsAndColumns", pages=list(range(n - 1, n - 1 + k)), margins=MARGINS, columns=1),
                   "document.inspect {}"], path, path)[-1]
        L, last = [], g["frames"][-1]
        for si, p in pages_of(ins)[n - 1:n - 1 + k]:
            x0 = p["bounds"][0] + MARGINS["outside" if p["side"] == "left" else "inside"]
            x1 = p["bounds"][2] - MARGINS["inside" if p["side"] == "left" else "outside"]
            L.append(j("text.thread", **{"from": last}, spread=si, rect=[x0, MARGINS["top"], x1, BOTTOM]))
            last = "$last.to"
        g = run(L + [j("story.get", story=story)], path, path)[-1]
    return g


def main(template, docx, out_dir, md=None):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    work = Path(template).parent
    a, b = work / "_a.designcraft", work / "_b.designcraft"
    res = run([j("file.open", path=str(Path(template).resolve()))] + setup(Path(docx).resolve()), template, a)
    ins, story = res[-1], res[-3]["story"]  # file.place, then the code-span style edit
    pages = pages_of(ins)
    back = next(i for i, (_, p) in enumerate(pages) if i > 0 and p["parent"] == "A-Parent")
    si, pb = pages[back][0], pages[back][1]["bounds"]
    on_back = [it["id"] for sp in ins["spreads"] if sp["index"] == si for it in sp["items"]
               if it.get("story") == story and pb[0] - 1 <= it["bounds"][0] < pb[2]]
    if md:
        figures(story, md, a, a)
    L = []
    for i in on_back:
        L += [j("text.removeFromThread", frame=i), j("edit.clear", ids=[i])]
    n = len(pages)
    L += [j("layout.pages.move", **{"from": back, "to": n - 1}),
          j("layout.pages.applyParent", pages=list(range(1, n - 1)), parent="B-Folio"),
          j("story.get", story=story)]
    g = run(L, a, b)[-1]
    g = run([j("object.textFrameOptions", columns=COLS, gutter=GUTTER, ids=g["frames"]),
             j("story.get", story=story)], b, a)[-1]
    shutil.copy(a, b)
    g = grow(b, story, g)
    # tables span both columns
    L = []
    text = g["text"].encode()
    full = COL_W  # one column: tables take the full text width
    for off in [i for i in range(len(text)) if text[i:i + 3] == "".encode()]:
        L += [j("text.select", story=story, anchor=off, focus=off),
              j("type.para", attrs={"spanColumns": {"kind": "span", "columns": 0}}),
              j("table.get", cells=False)]
    res = run(L, b, a)
    tables = [r for r in res if isinstance(r, dict) and "columns" in r and "anchor" in r]
    L = []
    info = table_info(md) if md else []
    for n, t in enumerate(tables):
        nc = len(t["columns"])
        wt = info[n]["weights"] if n < len(info) and len(info[n]["weights"]) == nc else [1] * nc
        L.append(j("text.select", story=story, anchor=t["anchor"], focus=t["anchor"]))
        L += [j("table.resizeBorder", axis="column", index=k, size=full * wt[k] / sum(wt)) for k in range(nc)]
        L.append(j("table.setCell", rows=[0, len(t["rows"]) - 1], cols=[0, nc - 1], vj="center"))  # Giovanni 8 Dec
        # header row, first column and the md's bold rows in semibold; values better / worse than the baseline coloured
        sel = lambda **p: [j("text.select", story=story, anchor=t["anchor"], focus=t["anchor"]), j("table.select", **p)]
        it = info[n] if n < len(info) and len(info[n]["weights"]) == nc else {"marks": [], "bold": []}
        for p in [dict(rows=[0, 0], what="row"), dict(cols=[0, 0], what="column")] + \
                 [dict(rows=[r, r], what="row") for r in it["bold"]]:
            L += sel(**p) + [j("type.char", attrs={"fontStyle": "SemiBold"})]
        for r, c, col in it["marks"]:
            L += sel(rows=[r, r], cols=[c, c], what="cell") + [j("type.char", attrs={"fill": col})]
        thin = {"weight": 0.4, "color": "SS Ink", "tint": 0.35}  # thin, light rules (Giovanni 8 Dec)
        L += [j("table.setCell", rows=[0, len(t["rows"]) - 1], cols=[0, len(t["columns"]) - 1], stroke={**thin, "edges": "all"}),
              j("table.options", border=thin, spaceBefore=2, spaceAfter=10, headerRows=1, repeatHeader=True)]
    # scenario codes marked in table cells by build.sh: drop the marks, colour the code
    L += [j("find.change", find=f"⟪{k}⟫", change=k, scope="document", attrs={"fill": c})
          for k, c in SCENARIO_FILL.items()]
    # front matter: contents on pages 2-3, list of tables and figures on pages 4-7 (1-based)
    L += [j("toc.generate", styles=["H1", "H2"], title="Contents", page=2, createBookmarks=True),
          j("toc.generate", entries=[{"style": "Table Caption", "level": 1}, {"style": "Figure Caption", "level": 1}],
            title="List of tables and figures", page=4, replace=False),
          # tighter entries, so the contents fit pages 2-3 above the page number (Giovanni 9 Dec)
          j("style.paragraph.edit", name="TOC Level 1", para={"spaceBefore": 4, "spaceAfter": 1}),
          j("style.paragraph.edit", name="TOC Level 2", para={"spaceBefore": 1, "spaceAfter": 1}),
          j("story.get", story=story), "document.inspect {}"]
    res = run(L, a, b)
    print("overset after columns:", res[-2].get("oversetChars"))
    # list of tables and figures: each entry keeps its label and gets the short title of list_titles.json
    short = json.loads(Path(md).with_name(Path(md).stem + "_list.json").read_text(encoding="utf-8")) if md else {}
    tocs = [r["story"] for r in res if isinstance(r, dict) and "entries" in r]
    lst = tocs[-1]
    txt = run([j("story.get", story=lst)], b, b)[0]["text"].encode()
    L, pos = [], 0
    for para in txt.split(b"\n"):
        lab = next((k for k in short if para.startswith(k.encode() + b" ")), None)
        tab = para.find(b"\t")
        if lab and tab > 0:
            start = pos + len(lab.encode()) + 1
            L.append((start, pos + tab, short[lab]))
        pos += len(para) + 1
    L = [c for s0, s1, t in reversed(L) for c in (j("text.select", story=lst, anchor=s0, focus=s1), j("text.insert", text=t, raw=True))]
    if L:
        run(L, b, b)
    # list entries tighter than the contents (16 Dec: the last 7 entries, A.2-A.8, did not fit the two pages)
    n_lst = len(run([j("story.get", story=lst)], b, b)[0]["text"])
    run([j("text.select", story=lst, anchor=0, focus=n_lst), j("type.para", attrs={"spaceBefore": 1, "spaceAfter": 1})], b, b)
    # contents run onto the facing page; the list of tables and figures onto the next spread too
    L = []
    sps = res[-1]["spreads"]
    for sp, more in ((sps[1], []), (sps[2], [])):
        left, right = sp["pages"]
        fr = next(it for it in sp["items"] if it.get("story") not in (None, story)
                  and it["bounds"][0] < left["bounds"][2])
        bx = fr["bounds"]  # lists use a taller frame than the body
        L.append(j("transform.resize", ids=[fr["id"]], **{"from": bx, "to": [bx[0], 40, bx[2], BOTTOM]}))
        last = fr["id"]
        for s, pg in [(sp, right)] + [(m, q) for m in more for q in m["pages"]]:
            x0 = pg["bounds"][0] + MARGINS["outside" if pg["side"] == "left" else "inside"]
            x1 = pg["bounds"][2] - MARGINS["inside" if pg["side"] == "left" else "outside"]
            L.append(j("text.thread", **{"from": last}, spread=s["index"], rect=[x0, 74.96, x1, BOTTOM]))  # first line level with the first entry under the title (Giovanni 9 Dec)
            last = "$last.to"
    run(L, b, a)
    final = out_dir / "thesis_layout.designcraft"
    pdf = out_dir / "thesis_layout.pdf"
    shutil.copy(a, final)
    export_pdf = [DC, "run", "--in", str(final), "--export", str(pdf)]

    def page_texts():
        subprocess.run(export_pdf, check=True, capture_output=True)
        n = int(subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0])
        return [subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True,
                               text=True).stdout for p in range(1, n + 1)]

    # a table is never split (Giovanni 8 Dec): move the caption of a split table to the next page, until none is split
    tables = table_ends(md) if md else []
    moved, moved_h = set(), set()
    heads_md = [m.group(1) for m in re.finditer(r"(?m)^#{2,3}\s+(\d.*?)\s*(?:\{.*\})?$", Path(md).read_text(encoding="utf-8"))] if md else []
    for _ in range(8):
        pages = page_texts()
        split = []
        for tag, last_cell in tables:
            pc = next((i for i, s in enumerate(pages) if i > FRONT_PAGES  # skip the list of tables
                       and re.search(r"(^|\n)" + re.escape(tag) + r" ", s)), None)
            if pc is None:
                continue
            after = pages[pc][re.search(re.escape(tag) + " ", pages[pc]).end():].split()
            if not all(w in after for w in last_cell):
                split.append(tag)
        split = [s for s in split if s not in moved]  # moved once and still split: longer than a page, header repeats
        moved |= set(split)
        print("split tables:", split)
        # a heading with fewer than 4 lines under it at the foot of a page goes to the next page (Giovanni 14 Dec)
        low = []
        for h in heads_md:
            flat = " ".join(h.split())
            for pg in pages[FRONT_PAGES + 1:]:
                lines = [x for x in pg.splitlines() if x.strip()]
                if lines and lines[-1].strip().isdigit():
                    lines = lines[:-1]
                if flat in [" ".join(x.split()) for x in lines]:
                    k = [" ".join(x.split()) for x in lines].index(flat)
                    if len(lines) - k - 1 < 4 and k > 0 and h not in moved_h:
                        low.append(h)
                    break
        moved_h |= set(low)
        print("headings moved:", [" ".join(h.split()) for h in low])
        if not split and not low:
            break
        text = run([j("story.get", story=story)], final, final)[0]["text"].encode()
        L = []
        heads = {i["tag"]: i["heading"] for i in table_info(md)}
        for tag in split:
            off = text.find(("\n" + tag + " ").encode()) + 1
            h = heads.get(tag)  # a heading right above the table moves with it (no orphan heading)
            if h and text.rfind(("\n" + h + "\n").encode(), 0, off) == off - len(h.encode()) - 2:
                off -= len(h.encode()) + 1
            ts = text[:off].decode(errors="ignore")  # a heading a short paragraph or two above the caption moves too
            for hm in heads_md:
                m = re.search(r"\n(" + r"\s+".join(map(re.escape, hm.split())) + r")\n", ts[-450:])
                if m:
                    off = len(ts[:len(ts) - 450 + m.start(1)].encode()) if len(ts) > 450 else len(ts[:m.start(1)].encode())
                    break
            L += [j("text.select", story=story, anchor=off, focus=off), j("type.para", attrs={"startParagraph": "nextFrame"})]
        for h in low:
            ts = text.decode()  # the heading's number and title may be split by any space character in the story
            m = re.search(r"\n(" + r"\s+".join(map(re.escape, h.split())) + r")\n", ts)
            off = len(ts[:m.start(1)].encode()) if m else 0
            print("move heading", " ".join(h.split()), "ok" if off else "NOT FOUND")
            if off > 0:
                L += [j("text.select", story=story, anchor=off, focus=off), j("type.para", attrs={"startParagraph": "nextFrame"})]
        L.append(j("story.get", story=story))
        grow(final, story, run(L, final, final)[-1])
    # page numbers of the contents and the list, read again from the final pages: the moves above shift pages
    # after the lists were generated (16 Dec: References was listed at 95, printed on 101)
    pages = page_texts()
    norm = [[" ".join(x.split()) for x in pg.splitlines() if x.strip()] for pg in pages]

    def page_of(key):
        lab = " ".join(key.split()[:2]) + " "
        for i in range(FRONT_PAGES + 1, len(norm)):
            ls = norm[i]
            if key.startswith(("Figure ", "Table ")):
                if any(x.startswith(lab) for x in ls):
                    return i + 1
            elif key in ls or key in [a + " " + b for a, b in zip(ls, ls[1:])]:
                return i + 1
        return None

    L, fixed = [], 0
    for sid in tocs:
        txt = run([j("story.get", story=sid)], final, final)[0]["text"].encode()
        pos, ed = 0, []
        for para in txt.split(b"\n"):
            tab = para.rfind(b"\t")
            if tab > 0:
                pg = page_of(" ".join(para[:tab].decode().split()))
                if pg and str(pg).encode() != para[tab + 1:].strip():
                    ed.append((pos + tab + 1, pos + len(para), str(pg)))
            pos += len(para) + 1
        fixed += len(ed)
        L += [c for s0, s1, s in reversed(ed) for c in (j("text.select", story=sid, anchor=s0, focus=s1),
                                                        j("text.insert", text=s, raw=True))]
    print("toc page numbers fixed:", fixed)
    if L:
        run(L, final, final)
        pages = page_texts()
    # blank pages (the page before a chapter that starts on the right): no page number; trailing blanks: delete
    blank = [p for p, s in enumerate(pages, 1) if 1 < p < len(pages) and not re.sub(r"\d", "", s).strip()]
    tail = [p for p in blank if all(q in blank for q in range(p, len(pages)))]
    tail = tail[len(tail) % 2:]  # keep page parity
    L = [j("layout.pages.applyParent", pages=[p - 1 for p in blank if p not in tail], parent=None)]
    if tail:
        L.append(j("layout.pages.delete", pages=[p - 1 for p in tail]))
    run(L, final, final)
    subprocess.run(export_pdf + ["--export", str(out_dir / "thesis_layout.idml")], check=True)


def table_info(md):
    """Per table in the numbered markdown: caption tag, column width weights, heading right above it (or None)."""
    out, rows, before = [], [], ""
    for line in Path(md).read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            rows.append(line)
        elif line.startswith(": Table ") and rows:
            cells = [[re.sub(r"\]\{[^}]*\}|\]\([^)]*\)|[*\[]|-?@\w+", lambda m: "x" * 24 if "@" in m.group() else "", c).strip()
                      for c in r.strip().strip("|").split("|")]  # a citation renders as ~24 characters
                     for r in rows if not re.fullmatch(r"\|[-|: ]+\|", r)]
            w = [min(max([(0.9 if len(cells[0][k]) <= 15 else 0.6) * len(cells[0][k]),  # short headers stay on one line
                          1.15 * max(map(len, cells[0][k].split() or [""]))]  # a header word is never split
                         + [len(r[k]) for r in cells[1:] if k < len(r)]), 45) + 5
                 for k in range(len(cells[0]))]  # headers wrap more readily than values
            body = [r for r in rows if not re.fullmatch(r"\|[-|: ]+\|", r)]
            marks = [(ri, ci, "SS Green" if "Better" in c else "SS Terracotta")
                     for ri, r in enumerate(body) for ci, c in enumerate(r.strip().strip("|").split("|"))
                     if 'custom-style="Better"' in c or 'custom-style="Worse"' in c]
            bold = [ri for ri, r in enumerate(body) if ri and all(c.strip().startswith(("**", "[**")) or not c.strip()
                                                               for c in r.strip().strip("|").split("|"))]
            h = re.match(r"#+\s+(.*?)\s*(\{.*\})?$", before)
            out.append({"tag": " ".join(line[2:].split()[:2]), "weights": w, "heading": h.group(1) if h else None,
                        "marks": marks, "bold": bold})
            rows = []
        elif line.strip():
            if not rows:
                before = line
            rows = []
    return out


def table_ends(md):
    """(caption tag, plain words of the table's last row) for each table in the numbered markdown."""
    out, rows = [], []
    for line in Path(md).read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            rows.append(line)
        elif line.startswith(": Table ") and rows:
            row = re.sub(r"[*_`|]|\[?-?@[^\]\s]*\]?", " ", rows[-1])
            words = [w for w in row.split() if re.fullmatch(r"[\w.,%()−–+-]+", w)][:4]  # plain tokens of the last row
            out.append((" ".join(line[2:].split()[:2]), words))
            rows = []
        elif line.strip():
            rows = []
    return out


if __name__ == "__main__":
    main(*sys.argv[1:5])
