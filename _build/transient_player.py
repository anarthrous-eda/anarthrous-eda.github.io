"""Shared FYSA field playback on the website and in the worked example."""

import json
from pathlib import Path


def styles(media):
    return f'<link rel="stylesheet" href="{media}transient.css">'


def video_player(media):
    """The three recordings use the desktop renderer and separate solver clocks."""
    source = Path(__file__).resolve().parents[1] / "assets/docs/fysa/transient-video-data.js"
    data = json.loads(source.read_text(encoding="utf-8").split("const fysaVideo = ", 1)[1].strip().removesuffix(";"))
    panels, readings = [], []
    for case, description in zip(data["cases"], (
        "The electric field spreads towards both ends of the plane pair.",
        "One local return reduces the field at the edges.",
        "Four nearby returns give the lowest peak plane voltage.",
    ), strict=True):
        n = case["returns"]
        label = {0: "No return via", 1: "One return via", 4: "Four return vias"}[n]
        size = f'width="{data["width"]}" height="{data["height"]}"'
        panels.append(f"""
    <div class="pulse-case">
      <div class="pulse-case-title"><strong>{label}</strong>
        <span>Peak |P1| <b>{case["peak"]:.1f} mV</b></span></div>
      <img src="{media}transient-video-{n}-still.png" {size} alt="{label} at 115 ps. {description}">
      <canvas {size} role="img" aria-label="{label}. {description}"></canvas>
    </div>""")
        readings.append(f'<span>{n} return{"s" if n != 1 else ""} <span class="pulse-value"></span></span>')
    stops = ",".join(f"{c} {i*10}% {i*10+10}%" for i, c in enumerate(data["bands"]))
    return f"""<figure class="pulse pulse-video" aria-label="Video preset with zero, one and four return vias">
  <div class="pulse-pair">{"".join(panels)}
  </div>
  <div class="pulse-key" style="--bands:linear-gradient(90deg,{stops})">
    <span>Jsurf · L2 outer &nbsp; 0 <i></i> {data["jsurfMax"]:g} A/m</span>
    <span>E field · edges &nbsp; 0 <i></i> {data["edgeMax"]:g} V/m</span>
  </div>
  <div class="pulse-live" hidden>
    <div class="pulse-plot">
      <div class="pulse-readings"><b>P1 <span>/ mV</span></b>{"".join(readings)}</div>
      <canvas role="img" aria-label="Signed voltage at P1 over 600 ps. Four returns give the smallest excursions."></canvas>
    </div>
    <div class="pulse-controls">
      <button type="button" class="pulse-play">Play</button>
      <input type="range" min="0" max="{len(data['time']) - 1}" step="1" value="{data['time'].index(115)}" aria-label="Video preset time">
      <span class="pulse-time"></span>
      <button type="button" class="pulse-jump" data-ps="115" aria-label="Pause at 115 ps">115 ps</button>
      <button type="button" class="pulse-jump" data-ps="350" aria-label="Pause at 350 ps">350 ps</button>
    </div>
  </div>
  <figcaption>Video preset · 14 × 4 mm · Standard mesh. <span class="pulse-still">The stills show 115 ps. </span>The headings give peak absolute voltage at P1 over 600 ps. All three views use the same two colour scales.</figcaption>
</figure>
<script defer src="{media}transient-video-data.js"></script>
<script defer src="{media}transient-data.js"></script>
<script defer src="{media}transient.js"></script>"""


def player(media, *, compact=False, embedded=False):
    """The two preview captures also work in print and without JavaScript."""
    cases = [
        ("A", "No return vias", "147", "card-transient.png",
         "Sheet current spreads across the plane without local returns."),
        ("B", "Four return vias", "19", "transient-four.png",
         "Four returns near the signal via confine most of the disturbance."),
    ]
    panels = "".join(f"""
    <div class="pulse-case">
      <div class="pulse-case-title"><strong><span>{key}</span> {title}</strong>
        <span>Peak |V| <b>{peak} mV</b></span></div>
      <img src="{media}{still}" alt="{alt}" width="784" height="338" loading="lazy">
      <canvas width="1000" height="504" role="img" aria-label="{alt}"></canvas>
    </div>""" for key, title, peak, still, alt in cases)
    markup = f"""<figure class="pulse{' pulse-compact' if compact else ''}"
    aria-label="Simulated plane voltage and electric field with zero or four return vias">
  <div class="pulse-pair">{panels}
  </div>
  <div class="pulse-key">
    <span>Electric field · 0 <i></i> ≥240 V/m</span>
    <label hidden><input type="checkbox" checked> L2 current arrows</label>
    <span class="pulse-probe">P1 · Plane voltage</span>
  </div>
  <div class="pulse-live" hidden>
    <div class="pulse-plot">
      <div class="pulse-readings"><b>P1 <span>/ mV</span></b>
        <span>A <span class="pulse-value"></span></span><span>B <span class="pulse-value"></span></span></div>
      <canvas role="img" aria-label="Plane voltage at P1 over one nanosecond. The largest excursions are about minus 147 mV without return vias and plus 19 mV with four."></canvas>
    </div>
    <div class="pulse-controls">
      <button type="button" class="pulse-play">Play</button>
      <input type="range" min="0" max="120" step="1" value="32" aria-label="Time in the transient simulation">
      <span class="pulse-time"></span>
      <button type="button" class="pulse-jump" title="Pause at the frame nearest 265 ps">Jump to 265 ps</button>
    </div>
  </div>
  <figcaption>FYSA · SI Lab simulation of a 100 ps pulse over 1 ns. Both views use the same field scale. Peak values are absolute voltages at P1, 6 mm from the signal via.</figcaption>
</figure>"""
    if embedded:
        return markup  # The video preset loads the shared player once for both figures.
    return markup + f"""
<script defer src="{media}transient-data.js"></script>
<script defer src="{media}transient.js"></script>"""


def feature(prefix, *, home=False):
    """prefix leads to site root from either the suite or a product page."""
    root = prefix + "fysa/docs/" if home else "docs/"
    return f"""<section class="pulse-feature" aria-labelledby="pulse-heading">
  <div class="pulse-intro">
    <div><span class="label">FYSA / Transient Simulator</span>
      <h2 id="pulse-heading">Return current at a signal via</h2>
      <p>Four ground vias, each 1.2 mm from the signal via, reduce the simulated peak
      voltage between the planes from 147 mV to 19 mV on this four-layer example.</p>
    </div>
    <div class="pulse-links">
      <a class="btn primary" href="{root}tutorials/via-return-path/">Run the tutorial →</a>
      <a class="btn ghost" href="{root}guide/transient-simulator/">Simulator guide</a>
    </div>
  </div>
  {player(prefix + "assets/docs/fysa/", compact=home)}
</section>"""
