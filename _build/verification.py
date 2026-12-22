"""Render verification cases and paired bar charts from the same table rows."""

from __future__ import annotations

import re
import tomllib
from html import escape
from pathlib import Path

KINDS = {"Formula", "Published value", "Independent code", "Published measurement"}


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
    """Link to the exact revision of FYTA that the numbers were taken from."""
    repo = f'https://github.com/anarthrous-eda/{figures["version"]["product"]}/blob/'
    path = source.partition("#")[0]
    return f'<a href="{repo}{figures["version"]["commit"]}/{source}">{escape(path)}</a>'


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
    chart = comparison(data) if "chart" in data else ""
    weak = data.get("weak")
    note = f'<p class="case-weak"><b>Limitation</b> {inline(weak)}</p>' if weak else ""
    return f"""<section class="case{" is-weak" if weak else ""} no-fig">
<div class="case-body"><h3>{escape(data["title"])}</h3>
<p class="case-ref"><span class="kind">{escape(data["kind"])}</span> {inline(data["reference"])}</p>
<div class="case-table"><table>
<thead><tr>{titles}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<p class="case-plain">{inline(data["plain"])}</p>{note}{chart}
<p class="case-src">{inline(data["mesh"])} Source: {source_link(data["source"], figures)}</p></div></section>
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
