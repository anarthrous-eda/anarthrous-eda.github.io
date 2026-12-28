"""Cases and figures for the Verification section of a product's documentation.

A Markdown page describes each comparison in a fenced block marked `case` (TOML) and
places a drawing or chart with an image whose address starts with `fig:`. Both are
turned into HTML here. The drawings are inline SVG, use the dimensions of the case where
its parts are large enough to see, and take their colours from docs.css so they follow the light and dark themes.

FYTA's pages use the `chart` line of a case, which plots its first two columns as bars.
FYPA's use named drawings. Their data comes from two files beside the pages: figures.toml
(numbers quoted from FYPA's docs/validation.md) and plots.json (written by
verification_data.py). FYSA's charts read its own plots.json, written by
fysa_verification_data.py.
"""

from __future__ import annotations

import json
import math
import re
import tomllib
from collections import defaultdict
from html import escape
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "_docs/fypa/verification"
FYSA = SOURCE.parents[1] / "fysa/verification"
REPO = "https://github.com/anarthrous-eda/"
KINDS = {
    "Formula",
    "Published value",
    "Independent code",
    "Published measurement",
    "Altium's own output",
    "Circuit identity",
}


def load_figures(folder: Path) -> dict:
    return tomllib.loads((folder / "figures.toml").read_text(encoding="utf-8"))


def substitute(text: str, figures: dict) -> str:
    """Replace {{table.key}} so that a number quoted on several pages has one home."""

    def value(match: re.Match) -> str:
        item = figures
        for key in match[1].split("."):
            item = item[key]
        return str(item)

    return re.sub(r"\{\{([\w.]+)\}\}", value, text)


def source_link(source: str, figures: dict) -> str:
    """Link to the exact revision of the product that the numbers were taken from.

    A product without a `commit` in figures.toml has a private repository. Name the file only.
    """
    version = figures["version"]
    path = source.partition("#")[0]
    if "commit" not in version:
        return f"{escape(path)} in the {version['product']} repository."
    return f'<a href="{REPO}{version["product"]}/blob/{version["commit"]}/{source}">{escape(path)}</a>'


def case(text: str, inline, figures: dict) -> str:
    """One comparison: drawing, reference, numbers, error and what it means."""
    data = tomllib.loads(text)
    if data["kind"] not in KINDS:
        raise ValueError(f"Unknown kind of evidence {data['kind']}")
    head = data.get("columns", ["", "Expected", figures["version"]["product"], "Error"])
    rows = []
    for row in data["rows"]:
        if len(row) != len(head):
            raise ValueError(f"Wrong number of columns in {data['title']}")
        cells = "".join(f"<td>{inline(cell)}</td>" for cell in row[1:])
        rows.append(f'<tr><th scope="row">{inline(row[0])}</th>{cells}</tr>')
    titles = "".join(f'<th scope="col">{escape(cell)}</th>' for cell in head)
    drawing = ""
    if data.get("figure"):
        drawing = f'<div class="case-fig">{draw(data["figure"], data["alt"])}</div>'
    chart = comparison(data) if "chart" in data else ""
    weak = data.get("weak")
    note = f'<p class="case-weak"><b>Limitation</b> {inline(weak)}</p>' if weak else ""
    source = f" Source: {source_link(data['source'], figures)}" if data.get("source") else ""
    return f"""<section class="case{" is-weak" if weak else ""}{"" if drawing else " no-fig"}">
{drawing}<div class="case-body"><h3>{escape(data["title"])}</h3>
<p class="case-ref"><span class="kind">{escape(data["kind"])}</span> {inline(data["reference"])}</p>
<div class="case-table"><table>
<thead><tr>{titles}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<p class="case-plain">{inline(data["plain"])}</p>{note}{chart}
<p class="case-src">{inline(data["mesh"])}{source}</p></div></section>
"""


def comparison(data: dict) -> str:
    """Plot the first two numeric columns from zero. Keep exact values in the table."""
    rows = data["rows"]
    values = [[float(cell.split()[0]) for cell in row[1:3]] for row in rows]
    scale = 225 / max(max(pair) for pair in values)
    height = 39 + 39 * len(rows)
    caption = escape(data["chart"])
    parts = [
        f'<figure class="chart"><svg class="draw" viewBox="0 0 390 {height}" '
        f'role="img" aria-label="{caption}">'
    ]
    for j, style in enumerate(("cu", "value")):
        x = 12 + j * 185
        parts.append(f'<rect class="{style}" x="{x}" y="6" width="15" height="9"/>'
                     f'<text x="{x + 21}" y="15">{escape(data["columns"][j + 1])}</text>')
        for i, pair in enumerate(values):
            y = 31 + 39 * i
            if j == 0:
                parts.append(f'<text x="87" y="{y + 15}" text-anchor="end">{escape(rows[i][0])}</text>')
            width = pair[j] * scale
            parts.append(f'<rect class="{style}" x="96" y="{y + j * 12}" width="{width:.2f}" height="10"/>'
                         f'<text x="{102 + width:.2f}" y="{y + j * 12 + 10}">{pair[j]:g}</text>')
    return "".join(parts) + f"</svg><figcaption>{caption}</figcaption></figure>"


# ---------------------------------------------------------------- drawing helpers


def n(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".") or "0"


class Drawing:
    def __init__(self, width: float, height: float):
        self.width, self.height = width, height
        self.parts: list[str] = []

    def add(self, tag: str, style: str, body: str = "", **attrs) -> None:
        text = "".join(
            f' {key.replace("_", "-")}="{n(v) if isinstance(v, (int, float)) else v}"'
            for key, v in attrs.items()
        )
        self.parts.append(f'<{tag} class="{style}"{text}>{body}</{tag}>')

    def rect(self, x, y, w, h, style="cu", rx=0):
        self.add("rect", style, x=x, y=y, width=w, height=h, rx=rx)

    def circle(self, x, y, r, style="cu", tip=""):
        self.add("circle", style, f"<title>{escape(tip)}</title>" if tip else "", cx=x, cy=y, r=r)

    def line(self, x1, y1, x2, y2, style="thin"):
        self.add("line", style, x1=x1, y1=y1, x2=x2, y2=y2)

    def path(self, d, style="cu"):
        self.add("path", style, d=d, fill_rule="evenodd")

    def poly(self, points, style="cu"):
        self.path("M" + "L".join(f"{n(x)} {n(y)}" for x, y in points) + "Z", style)

    def trace(self, points, style):
        self.path("M" + "L".join(f"{n(x)} {n(y)}" for x, y in points), style)

    def text(self, x, y, label, style="label", anchor="middle"):
        self.add("text", style, escape(label), x=x, y=y, text_anchor=anchor)

    def arrow(self, x1, y1, x2, y2, style="flow"):
        a = math.atan2(y2 - y1, x2 - x1)
        self.line(x1, y1, x2, y2, style)
        wings = [(x2 - 6 * math.cos(a + s), y2 - 6 * math.sin(a + s)) for s in (0.5, -0.5)]
        self.trace([wings[0], (x2, y2), wings[1]], style)

    def dim(self, x1, x2, y, label):
        """A horizontal dimension with its label underneath."""
        self.line(x1, y, x2, y, "thin")
        for x in (x1, x2):
            self.line(x, y - 3, x, y + 3, "thin")
        self.text((x1 + x2) / 2, y + 13, label)

    def svg(self, alt: str) -> str:
        return (
            f'<svg class="draw" viewBox="0 0 {n(self.width)} {n(self.height)}" role="img" '
            f'aria-label="{escape(alt)}">{"".join(self.parts)}</svg>'
        )


def ring(cx, cy, r) -> str:
    return (
        f"M{n(cx - r)} {n(cy)}a{n(r)} {n(r)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2 * r)} 0Z"
    )


def box(x, y, w, h) -> str:
    return f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}Z"


# ---------------------------------------------------------------- voltage drop


def strips() -> Drawing:
    """P1V_1W100L above P1V_1W50L. Lengths to scale, widths drawn ten times larger."""
    d = Drawing(400, 150)
    x, s = 30, 3.4
    for y, length, reading in [(22, 100, "47.1183 mV"), (84, 50, "23.4868 mV")]:
        d.rect(x, y, length * s, 14)
        for i in range(10, length, 10):
            d.line(x + i * s, y, x + i * s, y + 14, "cut")
        for end in (0, length):
            d.circle(x + end * s, y + 7, 4, "pad")
        d.dim(x, x + length * s, y + 24, f"{length} mm = {length} squares")
        d.text(x, y - 7, f"FYPA {reading} at 1 A", "label strong", "start")
    d.text(388, 96, "same width,", anchor="end")
    d.text(388, 112, "same ends", anchor="end")
    return d


def strip() -> Drawing:
    d = Drawing(200, 90)
    d.rect(20, 30, 160, 12)
    d.rect(16, 28, 6, 16, "pad")
    d.rect(178, 28, 6, 16, "pad")
    d.arrow(60, 18, 140, 18)
    d.dim(20, 180, 56, "18 mm long")
    return d


def bend() -> Drawing:
    d = Drawing(200, 130)
    d.poly([(24, 22), (150, 22), (150, 112), (124, 112), (124, 48), (24, 48)])
    d.rect(20, 20, 5, 30, "pad")
    d.rect(122, 110, 30, 5, "pad")
    d.trace([(40, 35), (118, 35), (137, 52), (137, 90)], "flow")
    d.circle(124, 48, 4, "hot")
    d.text(114, 66, "current crowds here", anchor="end")
    return d


def arc() -> Drawing:
    d = Drawing(200, 120)
    s, cx, cy = 14, 100, 98
    d.path(
        f"M{cx - 6 * s} {cy}A{6 * s} {6 * s} 0 0 1 {cx + 6 * s} {cy}H{cx + 4 * s}"
        f"A{4 * s} {4 * s} 0 0 0 {cx - 4 * s} {cy}Z"
    )
    for x in (-6, 4):
        d.rect(cx + x * s - 2, cy - 2, 2 * s + 4, 5, "pad")
    d.text(cx, cy - 22, "4 mm to")
    d.text(cx, cy - 8, "6 mm radius")
    return d


def disc() -> Drawing:
    d = Drawing(200, 130)
    d.circle(100, 64, 56)
    for x in (76, 124):
        d.circle(x, 64, 4, "pad")
    for k in (0, 14, 26):
        for sign in (1, -1) if k else (1,):
            d.path(f"M80 {64 + sign * k / 5}Q100 {64 + sign * k * 1.7} 120 {64 + sign * k / 5}", "flow")
    return d


def lshape() -> Drawing:
    d = Drawing(200, 130)
    s = 36
    d.poly([(40, 114), (40, 114 - s), (40 + 2 * s, 114 - s), (40 + 2 * s, 114 - 3 * s),
            (40 + 3 * s, 114 - 3 * s), (40 + 3 * s, 114)])  # fmt: skip
    d.rect(36, 114 - s, 5, s, "pad")
    d.rect(40 + 2 * s, 114 - 3 * s - 4, s, 5, "pad")
    d.text(76, 54, "3 x 3 units")
    return d


def vdp() -> Drawing:
    d = Drawing(200, 130)
    d.rect(55, 18, 90, 90)
    for x, y in ((55, 108), (145, 108)):
        d.circle(x, y, 5, "pad")
    for x, y in ((55, 18), (145, 18)):
        d.circle(x, y, 5, "probe")
    d.path("M61 104Q100 70 139 104", "flow")
    d.text(47, 22, "read", anchor="end")
    d.text(153, 22, "read", anchor="start")
    d.text(47, 112, "1 A in", anchor="end")
    d.text(153, 112, "out", anchor="start")
    return d


def neck() -> Drawing:
    d = Drawing(200, 110)
    s, x, y = 7, 12, 50
    outline = [(0, -5), (10, -5), (10, -1), (15, -1), (15, -5), (25, -5), (25, 5), (15, 5),
               (15, 1), (10, 1), (10, 5), (0, 5)]  # fmt: skip
    d.poly([(x + a * s, y + b * s) for a, b in outline])
    d.rect(x - 3, y - 5 * s, 4, 10 * s, "pad")
    d.rect(x + 25 * s - 1, y - 5 * s, 4, 10 * s, "pad")
    for a in (10, 15):
        for b in (-1, 1):
            d.circle(x + a * s, y + b * s, 3, "hot")
    d.text(100, 104, "10 mm wide, 2 mm at the neck")
    return d


def relief() -> Drawing:
    d = Drawing(200, 126)
    s, x0, y0 = 9, 10, 10
    cx, cy = x0 + 6 * s, y0 + 7 * s
    d.path(box(x0, y0, 20 * s, 12 * s) + ring(cx, cy, 1.5 * s))
    d.circle(cx, cy, s)
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        w, h = (0.7 * s, 0.5 * s) if a else (0.5 * s, 0.7 * s)
        d.rect(cx + a * 1.25 * s - w / 2, cy + b * 1.25 * s - h / 2, w, h, "cu flat")
    d.circle(cx, cy, 0.4 * s, "pad")
    d.rect(x0 + 20 * s - 1, y0, 4, 12 * s, "pad")
    d.text(cx + 2 * s, cy + 3 * s, "four spokes", "label on", "start")
    return d


def hatch() -> Drawing:
    d = Drawing(200, 100)
    s, x0, y0 = 14.5, 14, 14
    width, length = 4.8, 11.8
    holes = "".join(
        box(x0 + (2 + i * 0.6 + 0.1) * s, y0 + (j * 0.6 + 0.1) * s, 0.4 * s, 0.4 * s)
        for i in range(13)
        for j in range(8)
    )
    d.path(box(x0, y0, length * s, width * s) + holes)
    d.rect(x0 - 3, y0, 4, width * s, "pad")
    d.rect(x0 + length * s - 1, y0, 4, width * s, "pad")
    d.text(100, 97, "0.2 mm tracks, 0.6 mm pitch")
    return d


def twopads() -> Drawing:
    """Two 30 mil pads 70 mil apart on a wide plane, with 0.6 mm elements for scale."""
    d = Drawing(200, 120)
    s = 34
    d.rect(10, 8, 180, 88)
    r, pitch = 0.381 * s, 1.778 * s
    for x in (-pitch / 2, pitch / 2):
        d.circle(100 + x, 52, r, "pad")
    gap = pitch / 2 - r
    d.line(100 - gap, 80, 100 + gap, 80, "thin")
    d.line(100, 76, 100, 84, "thin")
    for x in (-gap, gap):
        d.line(100 + x, 76, 100 + x, 84, "thin")
    d.text(100, 112, "gap: under two 0.6 mm triangles")
    return d


def motz() -> Drawing:
    d = Drawing(200, 110)
    d.rect(20, 12, 160, 74)
    d.rect(20, 85, 80, 5, "pad")
    d.rect(179, 12, 5, 74, "pad")
    d.circle(100, 86, 4, "hot")
    d.text(60, 105, "held at 0")
    d.text(172, 52, "held at 500", "label on", "end")
    return d


# ---------------------------------------------------------------- current density


def hole_mesh() -> Drawing:
    """FYPA's own triangles, shaded by its own per-triangle current density."""
    data = json.loads((SOURCE / "plots.json").read_text(encoding="utf-8"))["hole"]
    d = Drawing(400, 316)
    s, cx, cy, top = 58, 200, 138, 2.02
    groups: dict[int, list[str]] = defaultdict(list)
    for x1, y1, x2, y2, x3, y3, j in data["triangles"]:
        points = [(cx + a * s, cy - b * s) for a, b in ((x1, y1), (x2, y2), (x3, y3))]
        groups[min(19, int(j / top * 20))].append(
            "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in points) + "Z"
        )
    d.parts.append('<clipPath id="hole-frame"><rect x="2" y="2" width="396" height="272"/></clipPath>')
    d.parts.append('<g clip-path="url(#hole-frame)">')
    for level, paths in sorted(groups.items()):
        d.add("path", "cell", d="".join(paths), fill_opacity=(level + 0.5) / 20)
    d.parts.append("</g>")
    d.text(cx, cy + 4, "2 mm hole")
    d.arrow(12, 16, 62, 16)
    d.text(68, 20, "current", "label on", "start")
    for i in range(20):
        d.add("rect", "swatch", x=40 + i * 8, y=286, width=8, height=10, fill_opacity=(i + 0.5) / 20)
    d.text(34, 295, "0", anchor="end")
    d.text(206, 295, "twice the density far away", anchor="start")
    return d


def axes(d: Drawing, left, top, right, bottom, xs, ys, xlabel, ylabel) -> None:
    for y, label in ys:
        d.line(left, y, right, y, "grid")
        d.text(left - 6, y + 4, label, anchor="end")
    for x, label in xs:
        d.line(x, bottom, x, bottom + 4, "thin")
        d.text(x, bottom + 19, label)
    d.line(left, bottom, right, bottom, "axis")
    d.text((left + right) / 2, bottom + 36, xlabel)
    d.text(left - 24, top - 11, ylabel, anchor="start")


def key(d: Drawing, x, y, entries) -> None:
    for style, label, width in entries:
        if style.startswith("dot"):
            d.circle(x + 7, y - 4, 4, style)
        else:
            d.line(x, y - 4, x + 15, y - 4, style)
        d.text(x + 20, y, label, anchor="start")
        x += width


def hole_chart() -> Drawing:
    data = json.loads((SOURCE / "plots.json").read_text(encoding="utf-8"))["hole"]
    d = Drawing(400, 270)
    left, top, right, bottom = 38, 46, 390, 222

    def at(y, j):
        return left + (y - 1) / 5 * (right - left), bottom - (j - 0.8) / 1.4 * (bottom - top)

    axes(d, left, top, right, bottom, [(at(v, 1)[0], str(v - 1)) for v in range(1, 7)],
         [(at(1, v)[1], f"{v:.1f}") for v in (1, 1.5, 2)],
         "Distance from the edge of the hole, mm", "Times the density far away")  # fmt: skip
    d.trace([at(*p) for p in data["curve"]], "ref-line")
    for y, j in data["points"]:
        x, v = at(y, j)
        d.circle(x, v, 4, "dot", f"{y - 1:.2f} mm from the edge: FYPA {j:.2f} times")
    key(d, 120, 14, [("ref-line", "Formula", 86), ("dot", "FYPA, one triangle each", 100)])
    return d


def layers() -> Drawing:
    d = Drawing(200, 110)
    for y, h, label in [(22, 9, "1 oz: 0.3333 A"), (62, 18, "2 oz: 0.6667 A")]:
        d.rect(22, y, 156, h)
        d.text(100, y + h + 14, label)
    for x in (16, 176):
        d.rect(x, 18, 8, 66, "pad")
    return d


def corner() -> Drawing:
    """The diagonal from the inside corner of a bend, with the four test points."""
    d = Drawing(200, 130)
    s, x, y = 18, 118, 92
    d.poly([(12, y), (x, y), (x, 124), (x + 4 * s, 124), (x + 4 * s, y - 4 * s), (12, y - 4 * s)])
    for r in (0.4, 1, 2, 4):
        d.circle(x + r * s * math.sqrt(0.5), y - r * s * math.sqrt(0.5), 3, "dot")
    d.circle(x, y, 4, "hot")
    d.text(x - 8, y + 18, "no finite value", anchor="end")
    d.text(x - 18, y - 48, "points checked", "label on", "end")
    return d


# ---------------------------------------------------------------- vias


def ring_vias() -> Drawing:
    d = Drawing(200, 140)
    s, cx, cy = 7, 100, 64
    d.circle(cx, cy, 8 * s)
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.3
        x, y = cx + 3 * s * math.cos(a), cy - 3 * s * math.sin(a)
        d.line(cx, cy, x, y, "flow")
        d.circle(x, y, 3.6, "via")
    d.circle(cx, cy, 0.5 * s + 1, "pad")
    d.text(cx, 136, "1/6 A in each")
    return d


def pair_vias() -> Drawing:
    d = Drawing(200, 130)
    s, cx, cy = 5.4, 100, 62
    d.circle(cx, cy, 10.5 * s, "pad")
    d.circle(cx, cy, 10 * s)
    for x, r, label in [(-3, 2.2, "0.2 mm"), (3, 4.4, "0.5 mm")]:
        d.circle(cx + x * s, cy, r, "via")
        d.text(cx + x * s * 1.75, cy + 20, label, "label on")
    return d


def ladder_chart() -> Drawing:
    """Side view of the two strips above the current in each of the eight vias."""
    rows = json.loads((SOURCE / "plots.json").read_text(encoding="utf-8"))["ladder"]
    d = Drawing(400, 290)
    left, right, top, bottom = 42, 380, 108, 250
    step = (right - left) / 8
    xs = [left + (i + 0.5) * step for i in range(8)]
    d.rect(left - 24, 30, xs[-1] + 14 - left + 24, 7)
    d.rect(xs[0] - 14, 62, right + 18 - xs[0] + 14, 7)
    for x in xs:
        d.rect(x - 3, 37, 6, 25, "via")
    d.arrow(left - 24, 20, left + 6, 20)
    d.text(left + 12, 24, "1 A in, top copper", anchor="start")
    d.arrow(right - 12, 80, right + 18, 80)
    d.text(right - 18, 84, "1 A out, bottom copper", anchor="end")

    def y_of(v):
        return bottom - v / 0.4 * (bottom - top)

    for v in (0, 0.1, 0.2, 0.3, 0.4):
        d.line(left, y_of(v), right, y_of(v), "axis" if v == 0 else "grid")
        d.text(left - 6, y_of(v) + 4, f"{v:.1f}", anchor="end")
    d.text(left - 24, top - 14, "A", anchor="start")
    for i, (x, (got, want)) in enumerate(zip(xs, rows, strict=True)):
        y = y_of(got)
        d.path(f"M{n(x - 11)} {bottom}V{n(y)}h22V{bottom}Z", "value")
        d.line(x - 16, y_of(want), x + 16, y_of(want), "tick")
        d.text(x, y - 7, f"{got:.3f}")
        d.text(x, bottom + 16, str(i + 1))
    d.text((left + right) / 2, bottom + 34, "Via, from the feed end. Bar: FYPA. Line across: reference.")
    return d


def nine_vias() -> Drawing:
    d = Drawing(200, 126)
    s, x0, y0 = 9, 10, 10
    d.rect(x0, y0, 20 * s, 12 * s)
    d.rect(x0 - 3, y0, 4, 12 * s, "pad")
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            d.circle(x0 + (15 + i) * s, y0 + (7 + j) * s, 2.4, "via")
    for y in (38, 72, 100):
        d.arrow(28, y, 92, 66 + (y - 70) * 0.35)
    return d


def series_vias() -> Drawing:
    d = Drawing(200, 80)
    d.rect(10, 22, 64, 7)
    d.rect(126, 22, 64, 7)
    d.rect(62, 50, 76, 7)
    for x in (66, 130):
        d.rect(x, 22, 6, 35, "via")
    d.arrow(14, 13, 52, 13)
    d.arrow(144, 13, 182, 13)
    d.text(100, 73, "one path, so 1 A in each via")
    return d


def via_section() -> Drawing:
    """A via through two layers: the real barrel and hole, and the model of it."""
    d = Drawing(400, 180)
    for x0, title in ((10, "The real via"), (210, "FYPA's model of it")):
        d.text(x0 + 90, 14, title, "label strong")
        for y in (36, 118):
            if x0 == 10:
                d.rect(x0, y, 66, 16)
                d.rect(x0 + 114, y, 66, 16)
            else:
                d.line(x0, y + 8, x0 + 180, y + 8, "sheet")
        top, height = (36, 98) if x0 == 10 else (44, 82)
        for x in (66, 106):
            d.rect(x0 + x, top, 8, height, "via")
    d.text(100, 88, "hole")
    d.text(332, 72, "barrel,", anchor="start")
    d.text(332, 87, "centre to", anchor="start")
    d.text(332, 102, "centre", anchor="start")
    d.text(100, 156, "copper has thickness,")
    d.text(100, 172, "the hole is empty")
    d.text(300, 156, "each layer is a flat sheet,")
    d.text(300, 172, "not cut out at the hole")
    return d


def dots(rows, low, high, ticks, xlabel, *, label=150, row=19, mark=None, width=400) -> Drawing:
    """Horizontal error chart. `rows` holds (label, value, style) or a heading string."""
    d = Drawing(width, 34 + row * len(rows) + 40)
    right, top = width - 46, 14
    bottom = top + row * len(rows) + 6

    def x_of(v):
        return label + (v - low) / (high - low) * (right - label)

    if mark:
        d.rect(x_of(max(low, -mark)), top, x_of(mark) - x_of(max(low, -mark)), bottom - top, "mark")
    for v in ticks:
        d.line(x_of(v), top, x_of(v), bottom, "axis" if v == 0 else "grid")
        d.text(x_of(v), bottom + 16, f"{v:+d}" if v else "0")
    d.text(width / 2, bottom + 33, xlabel)
    y = top + row / 2 + 3
    for item in rows:
        if isinstance(item, str):
            d.text(0, y + 4, item, "label strong", "start")
        else:
            name, value, style, shown = item
            d.text(label - 10, y + 4, name, anchor="end")
            d.line(x_of(0), y, x_of(value), y, "stem")
            d.circle(x_of(value), y, 4.5, style, f"{name}: {shown} %")
            side = -1 if value < 0 else 1
            d.text(x_of(value) + side * 9, y + 4, shown, "label strong", "start" if side > 0 else "end")
        y += row
    return d


def via_weight() -> Drawing:
    rows = [
        (r["copper"], float(r["error"]), "dot", r["error"]) for r in load_figures(SOURCE)["via_weight"]["rows"]
    ]
    return dots(rows, -2.4, 6, [-2, 0, 2, 4, 6], "FYPA's via resistance against FEMM, %", label=140, row=24)


def via_array() -> Drawing:
    rows: list = []
    copper = None
    for r in load_figures(SOURCE)["via_array"]["rows"]:
        if r["copper"] != copper:
            copper = r["copper"]
            rows.append(copper)
        rows.append((r["layout"], float(r["error"]), "dot", r["error"]))
    return dots(rows, -4.6, 0.4, [-4, -3, -2, -1, 0], "Current in the busiest via against Elmer, %", label=196)


def via_field() -> Drawing:
    d = Drawing(200, 110)
    d.rect(10, 10, 180, 78)
    for i in range(5):
        for j in range(4):
            d.circle(56 + i * 22, 16 + 11 + j * 15, 3.3, "via")
    for y in (19, 34, 49, 64, 79):
        d.arrow(16, y, 40, y)
    d.text(100, 104, "current passes, vias carry none")
    return d


def lead_pad() -> Drawing:
    """Plan of the gull-wing case: 1.5 x 0.6 mm pad, 0.3 mm trace, 0.8 x 0.4 mm foot."""
    d = Drawing(200, 112)
    s, x, y = 62, 82, 46
    d.rect(4, y - 0.15 * s, x - 4, 0.3 * s)
    d.rect(x, y - 0.3 * s, 1.5 * s, 0.6 * s)
    d.rect(x, y - 0.3 * s, 0.3 * s, 0.6 * s, "gap")
    d.rect(x + 0.3 * s, y - 0.2 * s, 0.8 * s, 0.4 * s, "lead")
    d.arrow(12, y, 68, y)
    d.text(x + 0.7 * s, y + 4, "lead")
    d.line(x + 0.15 * s, y + 0.3 * s + 3, x + 0.15 * s, y + 0.3 * s + 14, "thin")
    d.text(x + 8, y + 0.3 * s + 28, "this copper is omitted")
    return d


def layer_change() -> Drawing:
    d = Drawing(200, 90)
    d.rect(10, 20, 96, 9)
    d.rect(94, 58, 96, 9)
    for x in (92, 102):
        d.rect(x, 20, 4, 47, "via")
    d.arrow(20, 12, 70, 12)
    d.arrow(130, 80, 180, 80)
    return d


# ---------------------------------------------------------------- geometry


def copper() -> Drawing:
    data = json.loads((SOURCE / "plots.json").read_text(encoding="utf-8"))["copper"]
    x0, y0, x1, y1 = data["bounds"]
    s = 388 / (x1 - x0)
    d = Drawing(400, (y1 - y0) * s + 12)
    path = []
    for flat in data["rings"]:
        points = [
            f"{6 + (flat[i] - x0) * s:.1f} {6 + (y1 - flat[i + 1]) * s:.1f}"
            for i in range(0, len(flat), 2)
        ]
        path.append("M" + "L".join(points) + "Z")
    d.path("".join(path))
    return d


def edges() -> Drawing:
    """Edge errors on one scale: 1 µm is 12 units."""
    d = Drawing(400, 126)
    left, s = 156, 12
    for i, (name, value, style) in enumerate(
        [("Worst edge, Top", 1.8, "value"), ("Pass mark", 10, "limit"), ("Deliberate 15 µm shift", 15, "value soft")]
    ):
        y = 12 + i * 30
        d.rect(left, y, value * s, 14, style)
        d.text(left - 10, y + 11, name, anchor="end")
        d.text(left + value * s + 7, y + 11, f"{value:g} µm", "label strong", "start")
    d.line(left, 6, left, 92, "axis")
    d.text(200, 116, "How far FYPA's copper edge is from Altium's")
    return d


# ---------------------------------------------------------------- AC


def cavity_chart() -> Drawing:
    data = json.loads((SOURCE / "plots.json").read_text(encoding="utf-8"))["cavity"]
    d = Drawing(400, 280)
    left, top, right, bottom = 48, 46, 388, 232
    lo, hi = -2.0, 2.0

    def at(mhz, z):
        x = left + math.log10(mhz) / math.log10(2000) * (right - left)
        return x, bottom - (math.log10(z) - lo) / (hi - lo) * (bottom - top)

    axes(d, left, top, right, bottom,
         [(at(v, 1)[0], t) for v, t in ((1, "1 MHz"), (10, "10"), (100, "100"), (1000, "1 GHz"))],
         [(at(1, v)[1], t) for v, t in ((0.01, "10 mΩ"), (0.1, "0.1 Ω"), (1, "1 Ω"), (10, "10 Ω"), (100, "100 Ω"))],
         "Frequency", "Transfer impedance")  # fmt: skip
    d.trace([at(f, z) for f, z in zip(data["mhz"], data["exact"], strict=True)], "ref-line wide")
    d.trace([at(f, z) for f, z in zip(data["mhz"], data["fypa"], strict=True)], "series")
    key(d, 190, 14, [("ref-line wide", "Formula", 90), ("series", "FYPA", 60)])
    return d


def cap_section() -> Drawing:
    """The current loop from a capacitor through its pads, runs, vias and planes."""
    d = Drawing(400, 170)
    d.rect(140, 16, 120, 34, "part")
    d.text(200, 37, "capacitor")
    d.rect(96, 50, 74, 7)
    d.rect(230, 50, 74, 7)
    d.rect(20, 118, 360, 7)
    d.rect(20, 142, 360, 7)
    d.rect(108, 57, 7, 61, "via")
    d.rect(285, 57, 7, 85, "via")
    d.rect(280, 116, 17, 11, "clear")
    d.rect(285, 112, 7, 18, "via")
    d.trace([(104, 112), (104, 64), (160, 64)], "flow")
    d.trace([(240, 64), (280, 64), (280, 110)], "flow")
    d.text(96, 90, "2 via", anchor="end")
    d.text(200, 82, "1 surface run")
    d.text(180, 138, "3 across the planes")
    return d


def cap_chart() -> Drawing:
    rows: list = []
    for heading, name in (("Development cases", "known"), ("Blind cases", "blind")):
        rows.append(heading)
        style = "dot" if name == "blind" else "dot hollow"
        for r in load_figures(SOURCE)["capacitor"][name]:
            rows.append((r["layout"], float(r["error"]), style, r["error"]))
    return dots(rows, -10, 27, [-10, 0, 10, 20], "FYPA's mounting inductance against FastHenry, %",
                label=196, mark=25)  # fmt: skip


# ---------------------------------------------------------------- self-check


def balance() -> Drawing:
    d = Drawing(400, 150)
    d.poly([(70, 26), (330, 26), (350, 60), (322, 122), (96, 122), (58, 84)])
    d.circle(110, 74, 9, "pad")
    d.circle(292, 52, 9, "pad")
    d.circle(270, 102, 6, "via")
    d.arrow(20, 74, 98, 74)
    d.arrow(302, 52, 384, 40)
    d.arrow(277, 104, 372, 130)
    d.text(16, 62, "in", anchor="start")
    d.text(388, 28, "out", anchor="end")
    d.text(388, 146, "out", anchor="end")
    d.text(212, 84, "total in = total out", "label on")
    return d


# ---------------------------------------------------------------- FYSA


def fysa_plot(name: str) -> dict:
    return json.loads((FYSA / "plots.json").read_text(encoding="utf-8"))[name]


def curves(xrange, yrange, xticks, yticks, xlabel, ylabel, series, keys) -> Drawing:
    """Line chart on linear axes. `series` is a list of (points, style), drawn in order."""
    d = Drawing(400, 270)
    left, top, right, bottom = 42, 46, 390, 222

    def at(x, y):
        return (left + (x - xrange[0]) / (xrange[1] - xrange[0]) * (right - left),
                bottom - (y - yrange[0]) / (yrange[1] - yrange[0]) * (bottom - top))  # fmt: skip

    axes(d, left, top, right, bottom, [(at(v, yrange[0])[0], f"{v:g}") for v in xticks],
         [(at(xrange[0], v)[1], f"{v:g}".replace("-", "−")) for v in yticks], xlabel, ylabel)  # fmt: skip
    for points, style in series:
        d.trace([at(*p) for p in points], style)
    key(d, 105, 14, keys)
    return d


def waveform_chart() -> Drawing:
    data = fysa_plot("waveform")
    return curves((20, 36), (-2, 6), range(20, 37, 4), range(-2, 7, 2), "Time, ns", "Volts",
                  [(data["ngspice"], "ref-line wide"), (data["fysa"], "series")],
                  [("ref-line wide", "ngspice", 90), ("series", "FYSA", 60)])  # fmt: skip


def measured_chart() -> Drawing:
    data = fysa_plot("measured")
    return curves((0, 14), (-1, 1), range(0, 15, 2), (-1, -0.5, 0, 0.5, 1), "Frequency, GHz",
                  "Real part of S21",
                  [(data["measured"], "ref-line wide"), (data["fysa"], "series")],
                  [("ref-line wide", "Measured", 100), ("series", "FYSA", 60)])  # fmt: skip


def via_chart() -> Drawing:
    data = fysa_plot("via")
    return curves((0, 20), (0, 0.4), range(0, 21, 5), (0, 0.1, 0.2, 0.3, 0.4), "Frequency, GHz",
                  "Complex error in S11",
                  [(data["fast"], "limit"), (data["solved"], "series")],
                  [("limit", "Fast model", 95), ("series", "Solve in 3D", 80)])  # fmt: skip


FIGURES = {
    f.__name__.replace("_", "-"): f
    for f in (
        strips, strip, bend, arc, disc, lshape, vdp, neck, relief, hatch, twopads, motz,
        hole_mesh, hole_chart, layers, corner, ring_vias, pair_vias, ladder_chart, nine_vias,
        series_vias, via_section, via_weight, via_array, via_field, lead_pad, layer_change,
        copper, edges, cavity_chart, cap_section, cap_chart, balance,
        waveform_chart, measured_chart, via_chart,
    )
}  # fmt: skip


def draw(name: str, alt: str) -> str:
    return FIGURES[name]().svg(alt)
