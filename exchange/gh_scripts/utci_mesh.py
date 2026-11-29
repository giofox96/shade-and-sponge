"""GhPython component 'UTCI MESH': Infrared UTCI of Porta as a coloured ground mesh, from scripts/infrared_utci_porta.py --run.
Inputs (all Item Access):
  folder  text, the full path of exchange/to_gh
  layout  text, S0 (today), S1b (city practice) or method (balanced)
  step    integer, cell size in m (1 = full 1 m grid; 2 or 4 for a lighter mesh)
  lo, hi  numbers, the colour scale in °C (default 26 and 46: the same scale for every layout, so they compare)
  diff    text, optional: a second layout; the mesh then shows layout minus diff (blue = cooler, red = hotter, ±3 °C)
Outputs:
  mesh    one mesh, one coloured square per cell, at ground height (+0.05 m), Grasshopper local frame (site_origin.json)
  values  UTCI (or the difference) per face, in face order
  info    cell count, mean and range"""
import csv, os
import Rhino.Geometry as rg
import System.Drawing as sd


def load(name):
    d = {}
    with open(os.path.join(folder, "infrared_utci_porta_%s.csv" % name)) as f:
        for r in csv.DictReader(f):
            d[(round(float(r["x"]), 1), round(float(r["y"]), 1))] = (float(r["z"]), float(r["utci"]))
    return d


def ramp(t, stops):
    t = max(0.0, min(1.0, t))
    k = min(int(t * (len(stops) - 1)), len(stops) - 2)
    u = t * (len(stops) - 1) - k
    a, b = stops[k], stops[k + 1]
    return sd.Color.FromArgb(*[int(a[i] + (b[i] - a[i]) * u) for i in range(3)])


HEAT = [(40, 63, 102), (157, 181, 150), (242, 240, 234), (140, 106, 36), (102, 56, 37)]   # deck palette: cool -> hot
DIV = [(40, 63, 102), (242, 240, 234), (102, 56, 37)]
s = int(step or 1)
lo_, hi_ = float(lo or 26.0), float(hi or 46.0)
A = load(layout)
B = load(diff) if diff else None
mesh, values = rg.Mesh(), []
for (x, y), (z, u) in A.items():
    if s > 1 and (round(x - 0.5) % s or round(y - 0.5) % s):
        continue
    if B is not None:
        if (x, y) not in B:
            continue
        u = u - B[(x, y)][1]
        c = ramp((u + 3.0) / 6.0, DIV)
    else:
        c = ramp((u - lo_) / (hi_ - lo_), HEAT)
    h = s / 2.0
    i = mesh.Vertices.Count
    for dx, dy in ((-h, -h), (h, -h), (h, h), (-h, h)):
        mesh.Vertices.Add(x + dx, y + dy, z + 0.05)
        mesh.VertexColors.Add(c)
    mesh.Faces.AddFace(i, i + 1, i + 2, i + 3)
    values.append(u)
mesh.Normals.ComputeNormals()
info = "%d cells, mean %.2f, min %.2f, max %.2f" % (len(values), sum(values) / max(len(values), 1), min(values or [0]), max(values or [0]))
