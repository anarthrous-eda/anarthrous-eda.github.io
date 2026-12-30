"""Copy for the tool-page mockups: one entry per tool, shared by every design
direction. Everything here comes from the tools' READMEs, docs and validation
pages; edit it here and rebuild with  python mockups/_src/build.py
"""

import tomllib
from pathlib import Path

# FYPA's figures that are still being improved have one home, shared with its Verification pages.
CHECKED = tomllib.loads((Path(__file__).resolve().parents[1] /
                         "_docs/fypa/verification/figures.toml").read_text(encoding="utf-8"))
CAPS = CHECKED["capacitor"]

GH = "https://github.com/anarthrous-eda/"

# Small HTML visuals used where an image would be a picture of a table.
CAPCHECK = """
<div class="w-cap">
  <div class="w-head"><span>Capacitor check</span><span>U4 · +1V0_CORE</span></div>
  <table>
    <thead><tr><th>Cap</th><th>Value</th><th>Loop L</th><th>Rating</th></tr></thead>
    <tbody>
      <tr><td>C114</td><td>100 nF 0402</td><td>0.42 nH</td><td><span class="st good">&#10003; Good</span></td></tr>
      <tr><td>C87</td><td>1 &micro;F 0402</td><td>0.61 nH</td><td><span class="st good">&#10003; Good</span></td></tr>
      <tr><td>C203</td><td>10 &micro;F 0805</td><td>0.98 nH</td><td><span class="st warn">! Marginal</span></td></tr>
      <tr><td>C12</td><td>22 &micro;F 1206</td><td>1.12 nH</td><td><span class="st warn">! Marginal</span></td></tr>
      <tr><td>C61</td><td>100 nF 0603</td><td>1.64 nH</td><td><span class="st bad">&#10005; Poorly connected</span></td></tr>
    </tbody>
  </table>
</div>"""

NOISE = """
<div class="w-noise">
  <div class="w-head"><span>Noise budget</span><span>AIN_P · ADC input, DC&ndash;20 kHz</span></div>
  <div class="w-bars">
    <div class="w-bar"><span>Crosstalk from SPI_CLK</span><i style="--v:41%"></i><b>41 &micro;V</b></div>
    <div class="w-bar"><span>Supply, through PSRR</span><i style="--v:23%"></i><b>23 &micro;V</b></div>
    <div class="w-bar"><span>Return path at L3&rarr;L6 via</span><i style="--v:9%"></i><b>9 &micro;V</b></div>
  </div>
  <div class="w-total"><span>Total 48 &micro;V rms</span><span class="st good">&#10003; within 100 &micro;V budget</span></div>
</div>"""

HOTPARTS = """
<div class="w-hot">
  <div class="w-head"><span>Hot parts</span><span>Oven_LED_pcb</span></div>
  <p class="w-sum">Solved in 2.3 s. Hottest 164.8 &deg;C; <b>42 over limit</b>.</p>
  <ul>
    <li><span>D12</span><span>Tj 164.8 &deg;C</span><span class="st bad">186 %</span></li>
    <li><span>D20</span><span>Tj 163.2 &deg;C</span><span class="st bad">184 %</span></li>
    <li><span>D11</span><span>Tj 163.2 &deg;C</span><span class="st bad">184 %</span></li>
    <li><span>D14</span><span>Tj 163.1 &deg;C</span><span class="st bad">184 %</span></li>
    <li><span>D8</span><span>Tj 163.1 &deg;C</span><span class="st bad">184 %</span></li>
  </ul>
</div>"""

# FYTA's standard 4-layer sandbox stackup (fyta/data/stackups.json), with the
# top layer changed from bare to partial, as a user would for a routed layer.
SANDBOX = """
<div class="w-cap">
  <div class="w-head"><span>Sandbox board</span>
    <span style="text-transform:none">80 &times; 60 mm &middot; 4-layer, 1.6 mm</span></div>
  <table>
    <tr><th>Layer</th><th>Copper</th><th>Fill</th><th>Net</th></tr>
    <tr><td>Top</td><td>35 &micro;m</td><td><span class="st warn">Partial 30 %</span></td><td>GND</td></tr>
    <tr><td>Inner 1</td><td>17.5 &micro;m</td><td><span class="st good">Solid</span></td><td>GND</td></tr>
    <tr><td>Inner 2</td><td>17.5 &micro;m</td><td><span class="st good">Solid</span></td><td>PWR</td></tr>
    <tr><td>Bottom</td><td>35 &micro;m</td><td>Bare</td><td>&mdash;</td></tr>
  </table>
</div>"""


TOOLS = {
    # ------------------------------------------------------------------ FYPA
    "fypa": dict(
        docs="docs/", verify="docs/verification/",
        validation_title="Solver verification",
        limits_label="Scope of analysis",
        limits_title="Model and operating limits",
        name="FYPA", role="Power Analyser", expansion="FEM Y-parameter Power Analyser",
        accent="#376C4B", bright="#5ec962", ramp=["#3b528b", "#21918c", "#5ec962", "#fde725"],
        mark="../assets/fypa-mark.png", icon="../assets/pa-icon.svg",
        word="../assets/fypa-wordmark.png", word_dark="../assets/fypa-wordmark-dark.png",
        status=("Released", "released"),
        cta=("Download for Windows", GH + "FYPA/releases/latest"),
        cta2=("View on GitHub", GH + "FYPA"),
        head_a="Every millivolt,", head_em="accounted for.", head_b="",
        lede=("FYPA solves your board's power delivery network from DC up to the plane "
              "resonances: the voltage drop on every rail, and whether your decoupling meets "
              "its target impedance. Free and open source, straight from your design files."),
        formats=["Altium", "KiCad", "Gerber"],
        hero=("img/fypa-hero.png", "FYPA's 3D view of the voltage drop across the 2V5_SL plane of a 16-layer board", "real",
              "FYPA &mdash; voltage drop across the 2V5_SL plane in 3D, 16-layer board"),
        stats=[("0.49 %", "voltage drop in traces, bends, planes and vias, against formulas"),
               ("1.85 %", "current density along a trace, against formulas; up to 5.08 % beside a small pad or hole"),
               ("0.4 %", "busiest via of an array in 1 oz copper, against a 3D solver; up to 3.5 % low in 2 oz"),
               ("3.5 %", "plane impedance from 1 MHz to 2 GHz, against a formula")],
        stats_note=(f"Worst errors at FYPA's default settings, source code of {CHECKED['version']['date']}. "
                    "Voltage between two pads 1 mm apart reads 2.30 % low. No bench measurement has been made yet. "
                    '<a href="docs/verification/">Verification summary</a>'),
        pillars=[
            dict(k="DC &middot; Voltage drop", t="Every millivolt, on every layer",
                 b="A finite-element solve of the copper as drawn: planes, pours, traces and vias. "
                   "Pan, zoom and probe a GPU heatmap of voltage, drop, current density or power density.",
                 li=["Each load's pin voltage checked against its minimum, nominal and worst case",
                     "Per-via currents, so you see which barrels carry the load",
                     "LDOs and switchers solved with their input and output rails together",
                     "Fuses, ferrites and sense resistors in the path"],
                 img="img/fypa-drop.png", kind="real", cap="Voltage drop on the CM5 IO Board's +5 V and M.2 rails."),
            dict(k="AC &middot; Impedance", t="Impedance against target, up to the plane resonances",
                 b="|Z| at each load against its target impedance, with the worst peaks and their Q. "
                   "Pick the depth: lumped, position-aware quasi-static, or a plane solve that treats "
                   "the plane pair as a lossy cavity and finds its resonances.",
                 li=["Three model levels, from seconds to the cavity modes",
                     "Target from your ripple budget and transient current",
                     "Worst peaks listed with frequency and Q"],
                 img="img/fypa-z-compare.png", kind="real", cap="The M.2 rail's |Z|, as designed and with a 100 &micro;F capacitor added."),
            dict(k="Decoupling", t="Find the capacitors that aren't helping",
                 b="Every decoupling capacitor's mounted loop inductance, rated Good, Marginal or "
                   "Poorly connected. A model library, DC-bias derating, and vendor Touchstone and SPICE import.",
                 li=["Compare decoupling options as cases, side by side",
                     "A BOM change list for the option you choose"],
                 img="img/fypa-capcheck.png", kind="real", cap="The capacitor check on the CM5 IO Board, rated per part."),
            dict(k="Editor mode", t="Set up on the board, not in the schematic",
                 b="Click a part to make it a source or a sink, or drop a marker on any copper. "
                   "Edits live in a small .fypa file beside the design: your Altium or KiCad files are never changed.",
                 li=["Schematic PDN_* parameters still work, and travel with the design",
                     "Re-solves reuse the cached extraction, so they're quick"],
                 img="img/fypa-editor.png", kind="real", cap="Editor mode: the CM5 module set up as a 2.5 A sink."),
            dict(k="Scenarios", t="Change the copper, not the board",
                 b="Re-solve with heavier copper, a hotter board, other via plating or fill, and compare "
                   "with the base: a difference heatmap, the headline per rail, and every pin marked better or worse.",
                 li=["Copper weight, temperature, via plating and fill",
                     "The electro-thermal model, on or off"],
                 img="img/fypa-voltage.png", kind="real", cap="Voltage across the Sandbox example's test rails."),
            dict(k="Reports &amp; CI", t="A pass / fail report your pipeline can read",
                 b="HTML or PDF design reports with pass / fail rules, and a command line that runs "
                   "the whole pipeline without the viewer.",
                 li=["Readiness report before you solve", "Usable as a CI gate"],
                 img="img/fypa-report.png", kind="real", cap="A design report's summary: every rail, pass or fail."),
        ],
        compare=dict(before="img/fypa-z-before.png", after="img/fypa-z-after.png", kind="real",
                     t="Fix the decoupling. Watch the peak drop.",
                     b="As laid out, the CM5 IO Board's M.2 rail rings at 195 kHz: 255 m&Omega;, 1.5&times; "
                       "its target. One 100 &micro;F polymer capacitor damps the peak to 36 m&Omega;."),
        feature=dict(img="img/fypa-irdrop.png", kind="ill", k="DC solve",
                     t="From the regulator to the last ball of the BGA",
                     b="Current finds its own way through splits, antipads and via fields. FYPA follows it "
                       "and shows where the copper is too thin to carry it.",
                     cap="Voltage and current paths on a 1 V plane with a split and three BGA loads."),
        steps=[("Open your design", "Altium .PrjPcb, KiCad .kicad_pro or a Gerber set. FYPA reads the files itself."),
               ("Say where power goes", "Make parts sources or sinks in editor mode, or with PDN_* parameters in the schematic."),
               ("Press Run", "Read the heatmap, then each load's voltage and margin on the Nodes tab.")],
        code=[("# solve and open the viewer", ""),
              ("python FYPA.py gui", "Board.kicad_pro"),
              ("# headless: readiness report, then solve", ""),
              ("python FYPA.py load", "Board.PrjPcb"),
              ("python FYPA.py solve", "Board.PrjPcb out.pkl")],
        vtable=dict(label="Against formulas and other solvers",
                    cols=["Case", "Compared with", "FYPA", "Expected", "Error"], rows=[
            ["Straight trace, 0.15 &times; 18 mm", "Formula, R<sub>s</sub>&middot;L/W", "57.6518 m&Omega;", "57.6230 m&Omega;", "+0.05 %"],
            ["Right-angle bend, 1 mm trace", "Formula, conformal map", "11.3003 m&Omega;", "11.3127 m&Omega;", "&minus;0.11 %"],
            ["Spreading from a 0.3 mm via", "Formula, log spreading", "0.3160 m&Omega;", "0.3162 m&Omega;", "&minus;0.06 %"],
            ["Plane resonance, sixth mode", "Formula, cavity", "2164.90 MHz", "2168.59 MHz", "&minus;0.17 %"],
            ["Thermal relief", "FEMM", "1.75349 sq", "1.77833 sq", "&minus;1.40 %"],
            ["Busiest of 25 vias, 2 oz", "Elmer, 3D", "0.07532 A", "0.07802 A", "&minus;3.46 %"],
            ["Capacitor mounting, worst of " + CAPS["count"], "FastHenry", CAPS["worst_fypa"].replace(" ", "&nbsp;"),
             CAPS["worst_fasthenry"].replace(" ", "&nbsp;"), "+" + CAPS["worst_high"]]]),
        vimg=("img/fypa-validation.png", "FYPA's plane solve over the closed-form cavity, 1 MHz to 2 GHz."),
        limits=["No bench measurement has been made yet. FYPA is a design aid: check what matters on hardware.",
                "A component pad has no resistance of its own, so a short feed to a pad shows too little drop.",
                "In 2 oz copper on a thin board the busiest via of an array reads 1.2 to 3.5 % low.",
                f"Capacitor mounting inductance reads up to {CAPS['board_low']} low or {CAPS['worst_high']} high.",
                "AC analysis needs an Altium or KiCad design; Gerber is DC only.",
                "The IC's package and die capacitance aren't modelled; they take over at the highest frequencies.",
                "Windows build; on Linux and macOS, run it from source."],
        faq=[("What does it cost?", "Nothing. FYPA is free and open source under the AGPL-3.0."),
             ("Do I need Altium installed?", "No. FYPA reads Altium and KiCad files itself."),
             ("How accurate is it?", "Voltage drop is within 0.49 % of formulas for traces, bends, planes and vias. Harder cases are further out. The Verification pages list them all.")],
    ),

    # ------------------------------------------------------------------ FYSA
    "fysa": dict(
        docs="docs/", verify="docs/verification/",
        validation_title="Solver verification",
        limits_title="Known limitations",
        name="FYSA", role="Signal Analyser", expansion="FEM Y-parameter Signal Analyser",
        accent="#365D8D", bright="#fca636", ramp=["#8f0da4", "#e16462", "#fca636", "#f0f921"],
        mark="../assets/fysa-mark.svg", icon="../assets/sa-icon.svg",
        word="../assets/fysa-wordmark.svg", word_dark="../assets/fysa-wordmark-dark.svg",
        status=("Released", "released"),
        cta=("Download for Windows", GH + "FYSA/releases/latest"),
        cta2=("FYSA on GitHub", GH + "FYSA"),
        head_a="Signal integrity,", head_em="from trace to eye.", head_b="",
        lede=("FYSA traces noise to its source (crosstalk, the supply, the return path) and checks "
              "that fast signals arrive clean and on time, with impedance, TDR, eye diagrams and "
              "channel verdicts. The Transient Simulator shows how a pulse crosses a via in Board mode "
              "and SI Lab. FYSA opens Altium, KiCad, Allegro, IPC-2581 and ODB++ designs."),
        formats=["Altium", "KiCad", "Allegro", "IPC-2581", "ODB++", "IBIS / IBIS-AMI", "Touchstone"],
        hero=("img/fysa-field.png", "Field lines around an edge-coupled microstrip pair", "real",
              "Odd-mode field around an edge-coupled microstrip pair"),
        stats=[("0.06 %", "stripline Z<sub>0</sub> against Cohn's exact result"),
               ("0.1 %", "coupled stripline, even and odd modes"),
               ("0.32 %", "microstrip Z<sub>0</sub> against Hammerstad&ndash;Jensen"),
               ("&le; 1.3 s", "slowest cross-section in the validation set")],
        stats_note="FYSA's 2D field solver against published exact results and formulas.",
        pillars=[
            dict(k="Noise", t="Every path noise takes to a victim",
                 b="Tag the aggressors and the victims, or set rules by net class and name. FYSA ranks "
                   "every pair, then simulates crosstalk, the supply path and the return path into a "
                   "noise budget per victim, in its own signal band.",
                 li=["Coupling scan ranked by coupled length, spacing and field-solved coefficients",
                     "Crosstalk as coupled lines, with the victim's amplifier, filter and converter",
                     "Supply noise through the rail's impedance and each part's PSRR",
                     "Scenarios: wider spacing, guard traces, a series resistor, slower edges"],
                 img="img/fysa-noise.png", kind="real", cap="A victim's noise, split by the path it took."),
            dict(k="Impedance &amp; TDR", t="Impedance along the whole route",
                 b="Trace impedance per layer and width against each net's target, read from your net "
                   "classes (50Z, 90Z_Diff). Follow a net's impedance along its route with its TDR; "
                   "the cursor marks the place on the board.",
                 li=["Reflections at every receiver, with a suggested series termination",
                     "Vias from their fields: antipads, nearby ground vias, stubs and back-drilling",
                     "Slots, splits and voids in the reference plane included in the simulation",
                     "Bus skew and SPI round-trip timing"],
                 img="img/fysa-tdr.png", kind="real", cap="Impedance along a PCIe pair, with its two vias and the TDR."),
            dict(k="Field solver", t="Cross-sections solved, not looked up",
                 b="Microstrip, stripline and coupled pairs, with soldermask, solved by a 2D field solver "
                   "in about a second. Stripline is within 0.1 % of exact results, and thin microstrip within "
                   "0.32 % of the published formula.",
                 li=["Each value shown with its typical accuracy", "An impedance calculator built in",
                     "Solve in 3D: a via, plane crossing or footprint solved with openEMS, a separate download"],
                 img="img/fysa-field.png", kind="real", cap="Odd-mode field of an edge-coupled microstrip pair."),
            dict(k="Interfaces", t="Checks for each bus and link",
                 b="A page for each interface found from the net names: I2C, SPI, SD/eMMC, DDR, PCIe, USB, LVDS "
                   "and MIPI, checked against its own limits as guidance. All pairs covers every differential pair: impedance, skew, loss, mode conversion and PRBS eyes "
                   "with transmit FFE, receive CTLE and DFE, judged pass, warning or fail against an interface profile.",
                 li=["The highest speed the routing supports, and what stops the next one",
                     "Datasheet figures typed in where the board does not hold them",
                     "Profiles for USB, PCIe, DDR, HDMI, LVDS, MIPI and more",
                     "Eye height and width at a set bit error ratio, with bathtub curves and a jitter budget",
                     "Eye masks, built in or typed in, with the margin",
                     "Touchstone S-parameter export"],
                 img="img/fysa-eye-hdmi.png", kind="real", cap="An HDMI 2.0 lane at 6 Gb/s, judged against its profile."),
            dict(k="SI Lab", t="Experiment before there is a board",
                 b="Draw a link on a schematic with IBIS or IBIS-AMI buffers and lines from a cross-section, "
                   "RLGC or Touchstone, then sweep the corners. The live engine re-runs as you edit.",
                 li=["FPGA IBIS files of hundreds of MB, indexed once and searched by pin",
                     "Typical, slow-weak and fast-strong corners, and sweeps",
                     "Supply droop and ground bounce in the Accurate engine. "
                     'Trace <a href="docs/tutorials/quiet-victim/">noise on a quiet rail</a> or '
                     'compare <a href="docs/tutorials/simultaneous-switching/">simultaneous and staggered switching</a>.',
                     "Send any routed signal from a board to SI Lab"],
                 img="img/fysa-whatif.png", kind="real", cap="A transmitter, a line, a receiver and the eye it gives."),
            dict(k="On the board", t="Results painted on the copper",
                 b="Colour the copper by impedance deviation, by crosstalk or by verdict. A Checklist lists "
                   "what the design doesn't say, most important first, with a button to where each is set.",
                 li=["Board check: 48 geometry rules on the layout, each with its limit and source",
                     "Summary tiles on every results tab", "A realistic 3D board view with component bodies",
                     "JSON output and exit codes for CI"],
                 img="img/fysa-viewer.png", kind="real", cap="The board view, coloured by impedance against each net's target."),
        ],
        compare=dict(before="img/fysa-eye-raw.png", after="img/fysa-eye-ctle.png", kind="real",
                     t="A 32 Gb/s eye, without and with CTLE",
                     b="A PCIe transmit pair run at 32 Gb/s with 10 ps edges, PRBS7. Drag to add 10 dB of "
                       "receive equalisation: the eye widens from 0.52 to 0.87 of a bit, and its opening grows "
                       "from 157 to 234 mV. CTLE cuts the low frequencies rather than boosting the high ones, "
                       "so the signal's overall swing is smaller. Both plots use the same voltage scale."),
        feature=dict(img="img/fysa-eye-hdmi.png", kind="real", k="Interfaces",
                     t="See the eye your receiver sees",
                     b="Loss, reflections and crosstalk all land in one picture, and FYSA tells you whether "
                       "it passes the interface you're building for.",
                     cap="An HDMI 2.0 lane at 6 Gb/s, PRBS7, judged against its interface profile."),
        steps=[("Open your design", "An Altium .PrjPcb or .PcbDoc, a KiCad .kicad_pcb, an Allegro .brd, an IPC-2581 .xml or an ODB++ job."),
               ("Tag what matters", "Click a signal and press A for aggressor or V for victim, or set rules by class and name."),
               ("Run the results tabs", "Impedance, Coupling, Board check, Noise, Signal Integrity and Interfaces, worst first, each saying what it assumed.")],
        code=[("# a routed board signal, into SI Lab", ""),
              ("python FYSA.py silab from-board", "Board.PrjPcb clk.whatif --net CLK"),
              ("# every corner, accurate engine, a PDF report", ""),
              ("python FYSA.py silab run", "clk.whatif --corner all --engine accurate --pdf clk.pdf")],
        vtable=dict(label="Formulas and independent solvers",
                    cols=["Case", "Compared with", "FYSA", "Expected", "Error"], rows=[
            ["Stripline w/b = 0.5, Dk 4", "Cohn (exact)", "50.186 &Omega;", "50.216 &Omega;", "&minus;0.06 %"],
            ["Coupled stripline, odd mode", "Cohn (exact)", "40.606 &Omega;", "40.646 &Omega;", "&minus;0.10 %"],
            ["Microstrip w/h = 1, Dk 4.3", "Hammerstad&ndash;Jensen", "71.654 &Omega;", "71.751 &Omega;", "&minus;0.14 %"],
            ["Microstrip under soldermask", "js-2d-fields, field solver", "50.99 &Omega;", "51.21 &Omega;", "&minus;0.4 %"],
            ["Overshoot on an unterminated line", "ngspice", "5.197 V", "5.195 V", "+0.04 %"],
            ["Via delay, fast model", "openEMS, 3D", "9.58 ps", "10.13 ps", "&minus;5 %"],
            ["Via stub resonance, fast model", "openEMS, 3D", "19.1 GHz", "20.8 GHz", "&minus;8 %"]]),
        vtable2=dict(label="Experimental validation",
                     cols=["Test configuration", "Source", "Quantity", "Error"], rows=[
            ["3 mm microstrip, two FR-4 boards", "scikit-rf project", "Impedance", "&minus;0.9 and +1.0 %"],
            ["Stepped microstrip", "scikit-rf project", "First S<sub>21</sub> minimum", "+3.6 %"],
            ["Open stubs, four-layer board", "Antmicro", "Resonance", "0.0 to &minus;6.1 %"],
            ["Narrow microstrip section", "Ziad Hatab, TU Graz", "Phase delay at 5 and 14 GHz", "&minus;0.1 and +0.3 %"]],
                     note="Dk and Df were fitted on a plain line where one was measured. The open stubs use the board file's Dk, "
                          "with <i>Model surface pads</i> off. With it on, the default, they resonate 2.9 to 11.8&nbsp;% low."),
        vimg=None,
        limits=["No measurement has been compared for stripline, differential pairs, vias, crosstalk or eyes.",
                "Microstrip dispersion is modelled for single traces only. Coupled traces use low-frequency values.",
                "The built-in 3D transient solver uses a finite four-layer coupon with straight feeds. Check peak voltages on a finer mesh.",
                "The fast via model puts a stub's resonance 5 to 8&nbsp;% too low. Solve critical vias in 3D.",
                "Ground copper beside a single trace is included in simulations and in the Impedance tab's <i>Along the path</i> view. The tab's table leaves it out.",
                "The Impedance tab passes a net with 95&nbsp;% of its length in tolerance, and judges a pair on its average for each layer. <i>Impedance deviation</i> on the board shows each stretch.",
                "The Coupling tab's crosstalk estimate assumes matched line ends. An unterminated victim can pick up more. The Noise tab simulates the actual ends.",
                "SI Lab's Live engine overstates overshoot where an IBIS clamp conducts. Use Accurate for those nets.",
                "The fast via model treats planes as endless, so it leaves out their resonances. The supply noise model includes them.",
                "Windows build; on Linux and macOS, run it from source."],
        faq=[("What does it cost?", "Nothing. FYSA is free and open source under the AGPL-3.0."),
             ("Does it need FYPA?", "No. FYSA runs on its own, and reads FYPA's PDN export when you give it one."),
             ("How accurate is it?", "Trace impedance is within 0.6 % of two independent field solvers. Via stubs and open stubs are further out. The Verification pages list the errors."),
             ("Which buffer models?", "Ideal, IBIS and IBIS-AMI, with the vendor's equaliser libraries.")],
    ),

    # ------------------------------------------------------------------ FYTA
    "fyta": dict(
        docs="docs/",
        name="FYTA", role="Thermal Analyser", expansion="FEM &Psi;-parameter Thermal Analyser",
        accent="#A34532", bright="#ff7a1a", ramp=["#1b2a8c", "#00a6d6", "#ffe14d", "#ff7a1a", "#e8261b"],
        mark="../assets/fyta-mark.svg", icon="../assets/ta-icon.svg",
        word="../assets/fyta-wordmark.svg", word_dark="../assets/fyta-wordmark-dark.svg",
        status=("Released", "released"),
        cta=("Download for Windows", GH + "FYTA/releases/latest"),
        cta2=("FYTA on GitHub", GH + "FYTA"),
        head_a="Heat,", head_em="mapped.", head_b="",
        lede=("FYTA models heat through every copper layer, the laminate and the vias, in still or "
              "moving air, and tells you how much margin each part's junction has left. From your "
              "Altium, KiCad or Gerber files, in seconds."),
        formats=["Altium", "KiCad", "Gerber", "STEP"],
        hero=("img/fyta-hero.png", "FYTA's 3D view of an LED board, its LEDs and resistors on the top layer's temperature", "real",
              "FYTA &mdash; Oven_LED_pcb in 3D, top layer temperature"),
        stats=[("0.11 %", "worst error across five closed-form checks"),
               ("0.002 %", "fin heat flow at a 0.1 mm&sup2; mesh"),
               ("4.5 K", "mean absolute junction error for fifteen powered parts with solved air"),
               ("200+", "rated heatsinks, ready to drop on a part")],
        stats_note="Errors against closed-form heat-transfer results and published measurements, from FYTA's validation report. <a href=\"docs/verification/\">Verification summary</a>",
        verify="docs/verification/",
        validation_title="Solver verification",
        limits_label="Scope of analysis",
        limits_title="Model and operating limits",
        pillars=[
            dict(k="Temperatures", t="Every layer, as it is drawn",
                 b="A steady-state finite-element model of each copper layer, the laminate between them and "
                   "the vias, cooled by natural or forced convection and by radiation. Probe it per layer, "
                   "stack it in 3D, or raise it into a relief.",
                 li=["Heat-flow and power-density views show the paths heat takes",
                     "Where each part's heat goes: case, vias, laminate, copper",
                     "Every number says which model produced it"],
                 img="img/fyta-viewer.png", kind="real", cap="An LED oven board, solved in 2.3 s with the correlations."),
            dict(k="Junction margins", t="How much margin every part has left",
                 b="From each part's &theta;<sub>JC</sub> and &theta;<sub>JB</sub> (the JEDEC two-resistor model), "
                   "FYTA estimates the part's junction temperature and how much of its thermal budget it uses, "
                   "and flags any part over its limit or over 85 % of it.",
                 li=["Auto Setup fills currents, &theta;<sub>JC</sub>, &theta;<sub>JB</sub> and T<sub>j</sub> max from your data sheets, quoting each source",
                     "Import power from Excel or CSV, per part or per rail",
                     "Exposed pads joined through &theta;<sub>JC</sub>(bottom)"],
                 html=HOTPARTS, kind="real", cap="The Hot parts list from the board above."),
            dict(k="Relief", t="Heat as a landscape",
                 b="Raise the temperature into a relief, where each hotspot is a peak, with the thermal mesh "
                   "drawn over it to show how finely each place was solved.",
                 li=["Layers pulled apart in 3D", "Part bodies coloured by their temperature"],
                 img="img/fyta-relief.png", kind="real", cap="A Compute Module 5 carrier board's temperature as a relief."),
            dict(k="Heatsinks", t="200+ rated heatsinks, or create your own",
                 b="Browse over 200 manufacturers' rated sinks by maker, style, size and rating, or design a "
                   "plate-fin, pin-fin or cross-cut sink with a live 3D preview and export it as a STEP solid.",
                 li=["Rated by a data sheet's &theta;<sub>SA</sub>, or computed from the fins",
                     "Fins resolved in the solved air, as conducting solids",
                     "Sinks shared across parts, and heat-pipe bases"],
                 img="img/fyta-heatsink.png", kind="real", cap="A plate-fin sink on the Compute Module, solved with the air around it."),
            dict(k="Solved air", t="The air, solved in 3D",
                 b="Choose the air model beside Run. The correlations answer in seconds. Solved air works out "
                   "the air round the board on a 3D grid in tens of seconds to minutes, so parts sit in each "
                   "other's plumes and wakes, heatsink fins stand in it as solids, and each part radiates to "
                   "what it sees. Results and reports name the model used.",
                 li=["Still air, a set speed, or a fan's curve through a duct",
                     "A slice of the air and velocity arrows in 3D",
                     "STEP enclosures, radiation surroundings, altitude and chassis contacts"],
                 img="img/fyta-solved-air.png", kind="real", cap="Still air rising in a plume off a heatsinked part, shown as 3D velocity arrows."),
            dict(k="Sandbox boards", t="Before there's a layout",
                 b="Make a board in FYTA from its outline and a standard 2, 4, 6 or 8-layer stackup, place the "
                   "hot parts by hand, and see whether the plan holds before anyone routes a trace.",
                 li=["Rectangle, rounded or polygon outlines, with mounting holes",
                     "Each layer solid, partial or bare; copper pours drawn on any layer",
                     "Parts placed by hand, each standing on copper of its own"],
                 html=SANDBOX, kind="ill", cap="A 4-layer sandbox board's stackup."),
            dict(k="Reports", t="A record anyone can trace",
                 b="HTML or PDF reports with temperature maps, margins, inputs and their sources, and every "
                   "assumption, stamped with SHA-256 fingerprints of the design and the setup.",
                 li=["Never written over an older report", "JSON output and pass/fail exit codes for automated builds"],
                 code=True, kind="ill", cap=""),
        ],
        compare=dict(before="img/fyta-scenario-before.png", after="img/fyta-scenario-after.png", pos=72,
                     kind="real",
                     t="Try the heatsink before you commit.",
                     b="A scenario is a copy of the design with one thing changed. Here, a rated heatsink on the "
                       "Compute Module takes the board's hottest point from 80 &deg;C to 69 &deg;C."),
        feature=dict(img="img/fyta-relief.png", kind="ill", k="Relief",
                     t="Every hotspot is a peak",
                     b="The relief view turns a heatmap into terrain, so the parts that need attention stand "
                       "up on their own.",
                     cap="A board's temperature raised into a relief, with the thermal mesh over it."),
        steps=[("Open your design", "Altium, KiCad, or Gerber and drill files with a pick-and-place, or sketch a sandbox board."),
               ("Say what gets warm", "Type each part's power and pick its package, or let Auto Setup read the data sheets."),
               ("Set the air and run", "Still or moving air, ambient and altitude. Choose correlations or solved air, press F5 and read each part's margin.")],
        code=[("# what is still assumed", ""),
              ("python FYTA.py gaps", "Board.PrjPcb"),
              ("# temperatures and margins", ""),
              ("python FYTA.py run", "Board.PrjPcb")],
        vtable=dict(label="Analytical solutions and numerical benchmarks",
                    cols=["Case", "Reference", "FYTA", "Expected", "Error"], rows=[
            ["Slab, uniform heat", "Closed form", "36.3636 K", "36.3636 K", "+0.000 %"],
            ["Fin, rise at 25 mm", "Fin equation", "3.85114 K", "3.85113 K", "+0.000 %"],
            ["Annular fin, hub heat", "Bessel functions", "0.358671 W", "0.358294 W", "+0.105 %"],
            ["Thin plate, 2 mm source", "Spreading resistance", "37.3182 K", "37.3475 K", "&minus;0.078 %"],
            ["Vertical plate, 2 W", "Churchill&ndash;Chu + radiation", "10.0715 K", "10.0715 K", "&minus;0.000 %"],
            ["Heated cavity, solved air", "de Vahl Davis", "Nu 8.8252", "Nu 8.825", "+0.002 %"],
            ["Laminar channel, solved air", "Shah &amp; London", "Nu 7.485", "Nu 7.541", "&minus;0.743 %"]]),
        vtable2=dict(label="Experimental validation",
                     cols=["Test configuration", "Source", "Quantity", "Error"], rows=[
            ["Heated cube in a channel", "Meinders, TU Delft", "Heat transfer coefficient", "&minus;3 %"],
            ["One PQFP, still air to 4 m/s", "Eveloy, DCU", "Junction rise", "&minus;6 to &minus;15 %"],
            ["Fifteen PQFPs, all powered", "Eveloy, DCU", "Junctions, mean absolute error", "4.5 K"],
            ["Vented eight-board module", "Beckermann et al.", "Mean board rise", "+4 to &minus;17 %"]],
                     note="Results use solved air. The single-PQFP study uses a package resistance fitted in still air. Board examples are available under "
                          "File &gt; Open Example &gt; Validation."),
        vimg=None,
        limits=["Steady state only.",
                "In the <a href=\"docs/verification/packages/\">WQFN-16 comparison</a>, FYTA predicted "
                "a junction rise 30.5&nbsp;% above the data-sheet estimate with four thermal vias. "
                "The manufacturer does not specify the via pattern used for that estimate.",
                "Solved air typically takes tens of seconds to several minutes. NVIDIA GPUs can reduce solver time.",
                "At maximum power, solved air underpredicts the mean board temperature rise in the vented module by 17&nbsp;%.",
                "The LVEL model overpredicts heat transfer over the test cube. The default model uses laminar flow.",
                "Windows build; on Linux and macOS, run it from source."],
        faq=[("Is there a download?", "Yes: a Windows build on the releases page. On Linux and macOS, run it from source."),
             ("Do I need FYPA or FYSA?", "No. FYTA reads designs itself and needs neither."),
             ("Where do part values come from?", "From you, a spreadsheet, or Auto Setup reading your data sheets, each value with its source."),
             ("Do I need a graphics card?", "No. Solved air uses an NVIDIA card when there is one, and the processor when not."),
             ("Can I use it before I have a layout?", "Yes: make a sandbox board from its size and a standard stackup, and place the parts by hand.")],
    ),
}

ORDER = ["fypa", "fysa", "fyta"]
