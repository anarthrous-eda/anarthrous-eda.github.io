"""Shared FYSA field playback on the website and in the worked example."""


def styles(media):
    return f'<link rel="stylesheet" href="{media}transient.css">'


def player(media, *, compact=False):
    """The two preview captures also work in print and without JavaScript."""
    cases = [
        ("A", "No return vias", "120", "card-transient.png",
         "Sheet current spreads across the plane without local returns."),
        ("B", "Four return vias", "21", "transient-four.png",
         "Four returns near the signal via confine most of the disturbance."),
    ]
    panels = "".join(f"""
    <div class="pulse-case">
      <div class="pulse-case-title"><strong><span>{key}</span> {title}</strong>
        <span>Peak |V| <b>{peak} mV</b></span></div>
      <img src="{media}{still}" alt="{alt}" width="784" height="338" loading="lazy">
      <canvas width="1000" height="504" role="img" aria-label="{alt}"></canvas>
    </div>""" for key, title, peak, still, alt in cases)
    return f"""<figure class="pulse{' pulse-compact' if compact else ''}"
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
      <canvas role="img" aria-label="Plane voltage at P1 over one nanosecond. The largest excursions are about minus 120 mV without return vias and plus 21 mV with four."></canvas>
    </div>
    <div class="pulse-controls">
      <button type="button" class="pulse-play">Play</button>
      <input type="range" min="0" max="120" step="1" value="37" aria-label="Time in the transient simulation">
      <span class="pulse-time"></span>
      <button type="button" class="pulse-jump" title="Pause at the frame nearest 310 ps">Jump to 310 ps</button>
    </div>
  </div>
  <figcaption>FYSA · SI Lab simulation of a 100 ps pulse over 1 ns. Both views use the same field scale. Peak values are absolute voltages at P1, 6 mm from the signal via.</figcaption>
</figure>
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
      voltage between the planes from 120 mV to 21 mV on this four-layer example.</p>
    </div>
    <div class="pulse-links">
      <a class="btn primary" href="{root}tutorials/via-return-path/">Run the tutorial →</a>
      <a class="btn ghost" href="{root}guide/transient-simulator/">Simulator guide</a>
    </div>
  </div>
  {player(prefix + "assets/docs/fysa/", compact=home)}
</section>"""
