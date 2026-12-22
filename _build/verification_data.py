"""Solve the cases drawn on FYPA's Verification pages and store what the figures plot.

Run it with FYPA's own Python, from anywhere, when FYPA's solver or cases change:

    <FYPA>/.venv/Scripts/python.exe _build/verification_data.py <FYPA folder>

It only reads the FYPA folder. The result, _docs/fypa/verification/plots.json, is
checked in, so building the website needs neither FYPA nor this script.
"""

import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
FYPA = Path(sys.argv[1]).resolve()
OUT = Path(__file__).resolve().parents[1] / "_docs/fypa/verification/plots.json"
sys.path[:0] = [str(FYPA), str(FYPA / "tools")]

import numpy as np  # noqa: E402
import shapely  # noqa: E402
from shapely.geometry import Point, box  # noqa: E402

from fypa.acpdn.cavity import Physics, PortSpec, build_cavity, rectangular_cavity_z  # noqa: E402
from fypa.validation import current_density as cd  # noqa: E402
from fypa.validation import via_current as vc  # noqa: E402
from fypa.validation.core import T_1OZ_MM, drive, layer, solve  # noqa: E402


def hole() -> dict:
    """The mesh and per-triangle density round the hole of current_density.round_hole."""
    length, width, pad, a = 60.0, 20.0, 1.0, 1.0
    cx, cy = length / 2, width / 2
    shape = box(0, 0, length, width).difference(Point(cx, cy).buffer(a, quad_segs=48))
    lay = layer(shape)
    ends = (box(0, 0, pad, width), box(length - pad, 0, length, width))
    sol = solve([lay], [drive([(lay, ends[0])], [(lay, ends[1])], 1.0)])
    j0 = 1.0 / (width * T_1OZ_MM)
    tris = []
    for xy, tri, _v, p in sol._meshes(0):
        j = sol._face_j(0, p) / j0
        pts = xy[tri] - (cx, cy)
        mid = pts.mean(axis=1)
        for i in np.flatnonzero((abs(mid[:, 0]) < 4) & (abs(mid[:, 1]) < 3)):
            tris.append([*np.round(pts[i].ravel(), 3).tolist(), round(float(j[i]), 4)])
    # Triangles on the line across the flow, each with the formula at its own centre.
    f = sol.faces(0)
    dx, dy = f.xy[:, 0] - cx, f.xy[:, 1] - cy
    near = np.flatnonzero((abs(dx) < 0.12) & (dy > a) & (dy < 6))
    points = sorted(
        [round(float(dy[i]), 4), round(float(f.j[i]) / j0, 4)] for i in near
    )
    y = np.linspace(a, 6, 101)
    curve = cd._hole_field(np.zeros_like(y), y, a, width)
    return {
        "triangles": tris,
        "points": points,
        "curve": [[round(float(u), 3), round(float(v), 4)] for u, v in zip(y, curve)],
    }


def ladder() -> list:
    rows = [r for r in vc.via_ladder() if ", via " in r.case]
    return [[round(r.got, 6), round(r.exact, 6)] for r in rows]


def cavity() -> dict:
    """|Z| between two ports of the 100 x 60 mm plane pair, as tools/validation_numbers.py."""
    ph = Physics(h_mm=0.1, er=4.3, tand=0.02)
    ports = [PortSpec("A", ((20.0, 15.0),), 0.5, "probe"), PortSpec("B", ((75.0, 40.0),), 0.5, "cap")]
    m = build_cavity(box(0, 0, 100, 60), ph, ports, f_max_hz=2e9, accuracy="balanced", level="plane")
    f = np.geomspace(1e6, 2e9, 600)
    z = np.abs(m.z_matrix(f, "plane")[:, 0, 1])
    ref = np.abs(rectangular_cavity_z(100, 60, ph, (20, 15), (75, 40), f, n_modes=120, port_w_mm=0.9))
    print("cavity, worst difference", float(np.max(np.abs(z / ref - 1))))
    return {
        "mhz": [float(f"{v / 1e6:.5g}") for v in f],
        "fypa": [float(f"{v:.4g}") for v in z],
        "exact": [float(f"{v:.4g}") for v in ref],
    }


def copper() -> dict:
    """The Top copper of the board revision that Altium's Gerbers were made from."""
    import geometry_vs_gerber as gv

    manifest = gv.load_manifest()
    # Extraction may leave a cache beside the board, so work on a copy.
    with tempfile.TemporaryDirectory() as tmp:
        board = Path(shutil.copy(gv.fixture_pcbdoc(manifest), tmp))
        built = gv.fypa_board(board)
    top = next(i for i, name in built.layer_names.items() if name.startswith("Top"))
    shape = shapely.union_all(list(built.by_layer[top].values()))
    print("Top copper", shape.area, "mm2")
    rings = []
    for part in shapely.get_parts(shape):
        for ring in [part.exterior, *part.interiors]:
            xy = np.round(np.asarray(ring.simplify(0.05).coords)[:-1], 2)
            rings.append(xy.ravel().tolist())
    return {"bounds": [round(v, 2) for v in shape.bounds], "rings": rings}


commit = subprocess.run(
    ["git", "-C", str(FYPA), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True
).stdout.strip()
data = {"commit": commit, "hole": hole(), "ladder": ladder(), "cavity": cavity(), "copper": copper()}
assert all(math.isfinite(v) for v in data["cavity"]["fypa"])
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8", newline="\r\n")
print(OUT, OUT.stat().st_size, {k: len(v) for k, v in data.items()}, len(data["hole"]["triangles"]))
print("hole points", data["hole"]["points"], "max", max(t[-1] for t in data["hole"]["triangles"]))
