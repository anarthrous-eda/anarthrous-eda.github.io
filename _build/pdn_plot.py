"""FYSA shared-supply examples. The static previews and cursors use the same solver data."""

import json
from functools import cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "_docs/fysa/pdn-data.json"


@cache
def results():
    return json.loads(DATA.read_bytes())


def preview(kind):
    """A rail-droop chart for the tutorial card, print and browsers without scripts."""
    data = results()[kind]
    quiet = kind == "quiet"
    if quiet:
        series = zip(("VR1", "VR2", "VR3"), data["droop_mv"], strict=True)
        ticks = range(-10, 21, 10)
        stop, step = 16, 4
    else:
        series = [(f'{c["delay_ps"]:g} ps', c["droop_mv"][2]) for c in data["cases"]]
        ticks = range(-20, 31, 10)
        stop, step = 28, 7

    def y(value):
        return 54 + 154 * (ticks[-1] - value) / (ticks[-1] - ticks[0])

    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 276" '
             'font-family="Segoe UI, sans-serif" font-size="18" fill="#ccd6e1">',
             '<rect width="640" height="276" fill="#181e27"/>']
    label = "Rail droop" if quiet else "VR3 droop"
    lines.append(f'<text x="26" y="32" font-weight="600">{label} (mV)</text>')
    for v in ticks:
        h = y(v)
        lines.append(f'<path d="M64 {h:.1f}H600" stroke="#394557"/>'
                     f'<text x="52" y="{h + 6:.1f}" text-anchor="end">{v}</text>')
    for t in range(0, stop + 1, step):
        x = 64 + 536 * t / stop
        lines.append(f'<text x="{x}" y="256" text-anchor="middle">{t} ns</text>')
    if not quiet:
        lines.append(f'<path d="M64 {y(data["limit_mv"]):.1f}H600" '
                     'stroke="#ff8993" stroke-dasharray="7 5" stroke-width="2"/>')
    for i, (name, values) in enumerate(series):
        colour = ("#63caff", "#ffb654", "#d29aff")[i]
        x = 240 + 125 * i
        points = " ".join(f"{64 + 536 * t / stop:.1f},{y(v):.1f}"
                          for t, v in zip(data["time_ns"], values, strict=True))
        lines.append(f'<path d="M{x} 26h24" stroke="{colour}" stroke-width="4"/>'
                     f'<text x="{x + 32}" y="32">{name}</text>'
                     f'<polyline points="{points}" fill="none" stroke="{colour}" '
                     'stroke-linejoin="round" stroke-width="3"/>')
    return "\n".join([*lines, "</svg>", ""])


def figure(media, page):
    kind = page["pdn_plot"]
    if kind == "quiet":
        title = "Shared supply · One switching driver"
        description = "At 4.5 ns VR3 drops by 16.09 mV while port 3 draws almost no current."
    else:
        title = "U2 start delay · First 28 ns"
        description = "At 10.5 ns the VR3 drop falls from 26.52 to 16.09 mV when U2 starts 1000 ps later."
    # Embed just this lesson so local copies work without a server or a fetch request.
    samples = json.dumps(results()[kind], allow_nan=False, separators=(",", ":")).replace("<", "\\u003c")
    return f"""<figure class="pdn" id="pdn-plot" data-pdn="{kind}" aria-label="{title}">
  <img class="pdn-preview" src="{media}{page["image"]}" alt="{description}">
  <div class="pdn-live" hidden>
    <div class="pdn-tools">
      <strong>{title}</strong>
      <select aria-label="Plotted quantity"></select>
    </div>
    <svg class="pdn-chart" role="img" aria-label="{description}"></svg>
    <div class="pdn-strip">
      <b class="pdn-position"></b>
      <input type="range" min="0" step="1" aria-label="Plot cursor">
      <button type="button"></button>
    </div>
    <div class="pdn-values"></div>
  </div>
  <figcaption>{description}</figcaption>
  <script type="application/json">{samples}</script>
</figure>"""
