"""Write the FYSA tutorial downloads in assets/docs/fysa/examples.

    python _build/make_fysa_examples.py ../FYSA

The What-if topologies, the IBIS file and the I2C board are made up for the
tutorials. They describe no real product. LICENSE, NOTICE and the demo board come from the last
commit of the FYSA checkout given, so uncommitted changes there are ignored.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "assets/docs/fysa/examples"
IBIS = "Example_Buffers.ibs"
CORNERS = ("typ", "min", "max")
VCC = {"typ": 1.8, "min": 1.71, "max": 1.89}
C_COMP = 1.5e-12
KNEE = 0.6  # the clamp diodes conduct this far beyond the rails
R_CLAMP = 8.0


# --- the IBIS file ---------------------------------------------------------------------


def clamp_low(v):
    return np.minimum(0.0, v + KNEE) / R_CLAMP


def clamp_high(over):
    """Current for a pad *over* volts above the supply."""
    return np.maximum(0.0, over - KNEE) / R_CLAMP


def edge(ron: float, t_edge: float, vcc: float, v_fix: float, rising: bool, t: np.ndarray):
    """Die voltage into 50 ohm to *v_fix*, by small backward Euler steps."""
    fine = np.linspace(0, t[-1], 20 * (len(t) - 1) + 1)
    h = fine[1]
    g_fix = 1 / 50
    up = np.clip((fine - 0.1e-9) / t_edge, 0, 1)
    if not rising:
        up = 1 - up
    # The transistors are resistors and the clamps stay off, so each step is linear.
    v = (up[0] * vcc / ron + v_fix * g_fix) / (1 / ron + g_fix)
    out = [v]
    for k in up[1:]:
        v = (v * C_COMP / h + k * vcc / ron + v_fix * g_fix) / (C_COMP / h + 1 / ron + g_fix)
        out.append(v)
    return np.array(out)[::20]


def rows(x, columns, unit=".4f") -> str:
    return "\n".join(
        f"{a:{unit}}  " + "  ".join(f"{c[i]:.6e}" for c in columns) for i, a in enumerate(x)
    )


def three(values: dict, unit: str = "") -> str:
    return "  ".join(f"{values[c]:g}{unit}" for c in CORNERS)


def clamps() -> str:
    v = np.linspace(-1.8, 3.6, 109)
    low = rows(v, [clamp_low(v)] * 3)
    high = rows(v, [clamp_high(-v)] * 3)
    return f"[GND Clamp]\n{low}\n[POWER Clamp]\n{high}\n"


def cmos(name: str, ron: dict, t_edge: dict) -> str:
    v = np.linspace(-1.8, 3.6, 109)
    down = rows(v, [v / ron[c] for c in CORNERS])
    up = rows(v, [-v / ron[c] for c in CORNERS])
    t = np.linspace(0, 2.5e-9, 126)
    waves = []
    for rising in (True, False):
        for high in (False, True):
            fix = {c: VCC[c] if high else 0.0 for c in CORNERS}
            cols = [edge(ron[c], t_edge[c], VCC[c], fix[c], rising, t) for c in CORNERS]
            waves.append(
                f"[{'Rising' if rising else 'Falling'} Waveform]\nR_fixture = 50\n"
                f"V_fixture = {fix['typ']:g}\nV_fixture_min = {fix['min']:g}\n"
                f"V_fixture_max = {fix['max']:g}\n{rows(t, cols, '.4e')}\n"
            )
    ramp = "  ".join(
        f"{0.6 * VCC[c] * 50 / (50 + ron[c]):.4f}/{0.6 * t_edge[c] * 1e9:.3f}n" for c in CORNERS
    )
    return f"""|
[Model]  {name}
Model_type  Output
Polarity  Non-Inverting
C_comp  1.5pF  1.5pF  1.5pF
[Temperature Range]  25  85  0
[Voltage Range]  {three(VCC)}
[Pulldown]
{down}
[Pullup]
{up}
{clamps()}[Ramp]
dV/dt_r  {ramp}
dV/dt_f  {ramp}
R_load = 50
{"".join(waves)}"""


def ibis() -> str:
    v = np.linspace(-1.8, 3.6, 109)
    steer = {"typ": 3.5e-3, "min": 3.0e-3, "max": 4.0e-3}
    # Each leg steers its current behind 1 kohm to a 1.2 V common mode.
    down = rows(v, [steer[c] + (v - 1.2) / 1000 for c in CORNERS])
    up = rows(v, [-steer[c] + ((VCC[c] - v) - 1.2) / 1000 for c in CORNERS])
    return f"""[IBIS Ver]  5.0
[File Name]  {IBIS.lower()}
[File Rev]  1.0
[Source]  Generated for the FYSA tutorials
[Notes]  Made-up buffers for learning FYSA. They describe no real part.
Do not use them to judge a design.
[Component]  EXAMPLE_BUFFERS
[Manufacturer]  Anarthrous tutorials
[Package]
| variable  typ  min  max
R_pkg  0.1  0.05  0.15
L_pkg  1.5nH  1.2nH  1.8nH
C_pkg  0.4pF  0.3pF  0.5pF
[Pin]  signal_name  model_name  R_pin  L_pin  C_pin
1  DATA_STRONG  CMOS18_25OHM
2  DATA_MATCHED  CMOS18_50OHM
3  DATA_IN  CMOS18_IN
4  TX_P  LVDS_OUT
5  TX_N  LVDS_OUT
6  RX_P  LVDS_IN
7  RX_N  LVDS_IN
[Diff Pin]  inv_pin  vdiff  tdelay_typ  tdelay_min  tdelay_max
4  5  0.1  0  0  0
6  7  0.1  NA  NA  NA
[Series Pin Mapping]  pin_2  model_name
6  7  R_ODT_100
{cmos("CMOS18_25OHM", dict(typ=25, min=33, max=19), dict(typ=0.4e-9, min=0.55e-9, max=0.3e-9))}\
{cmos("CMOS18_50OHM", dict(typ=50, min=65, max=39), dict(typ=0.4e-9, min=0.55e-9, max=0.3e-9))}|
[Model]  CMOS18_IN
Model_type  Input
Vinl = 0.63
Vinh = 1.17
C_comp  2pF  2.4pF  1.6pF
[Model Spec]
Vinl  0.63  0.60  0.66
Vinh  1.17  1.11  1.23
[Temperature Range]  25  85  0
[Voltage Range]  {three(VCC)}
{clamps()}|
[Model]  LVDS_OUT
Model_type  Output
C_comp  1pF  1.2pF  0.8pF
[Temperature Range]  25  85  0
[Voltage Range]  {three(VCC)}
[Pulldown]
{down}
[Pullup]
{up}
[Ramp]
dV/dt_r  0.2/0.15n  0.17/0.2n  0.23/0.1n
dV/dt_f  0.2/0.15n  0.17/0.2n  0.23/0.1n
|
[Model]  LVDS_IN
Model_type  Input
C_comp  1.5pF  1.8pF  1.2pF
[Temperature Range]  25  85  0
[Voltage Range]  {three(VCC)}
{clamps()}|
[Model]  R_ODT_100
Model_type  Series
C_comp  0  0  0
[Voltage Range]  {three(VCC)}
[R Series]  100  110  90
|
[End]
"""


# --- the topologies --------------------------------------------------------------------


def topology(name, stimulus, blocks, wires, **settings) -> str:
    x = -240
    out = []
    for block_id, kind, params in blocks:
        out.append({"id": block_id, "type": kind, "pos": [x, 0], "params": params})
        x += 180
    data = {
        "format": "fysa-whatif",
        "version": 1,
        "name": name,
        "settings": {"corner": "typ", "engine": "live", "stimulus": stimulus, **settings},
        "blocks": out,
        "wires": wires,
        "sweeps": [],
    }
    return json.dumps(data, indent=1) + "\n"


STEP = {"kind": "step"}
PRBS_500 = {"kind": "prbs", "bit_rate_mbps": 500, "prbs_order": 7, "n_bits": 127}
DRIVER = {"v_low_v": 0, "v_high_v": 3.3, "r_out_ohm": 15, "rise_ps": 500, "fall_ps": 500}
LINE = {"z0_ohm": 50, "length_mm": 150, "eps_eff": 3.6}
RECEIVER = {"c_in_pf": 3, "vinh_v": 2, "vinl_v": 0.8}


def first_link() -> dict[str, str]:
    direct = [["U1.out", "T1.a"], ["T1.b", "U2.in"]]
    series = [["U1.out", "R1.a"], ["R1.b", "T1.a"], ["T1.b", "U2.in"]]
    ends = ("U1", "driver", DRIVER), ("T1", "tline", LINE), ("U2", "receiver", RECEIVER)
    fitted = [ends[0], ("R1", "resistor", {"r_ohm": 33}), *ends[1:]]
    return {
        "README.md": """# First link

A 3.3 V driver, 150 mm of 50 ohm line and a receiver, for the first FYSA
tutorial. Open a file with *File > Open...* in the What-if window.

| File | Circuit | Stimulus |
|---|---|---|
| `First_Link.whatif` | 15 ohm driver straight onto the line | Step |
| `First_Link_33R.whatif` | The same, with 33 ohm in series | PRBS7 at 500 Mb/s |
""",
        "First_Link.whatif": topology("First link", STEP, ends, direct),
        "First_Link_33R.whatif": topology("First link, 33 ohm", PRBS_500, fitted, series),
    }


def lvds_link() -> dict[str, str]:
    blocks = [
        ("TX", "driver", {"diff": True, "vod_v": 0.7, "vcm_v": 1.2, "r_out_ohm": 40,
                          "rise_ps": 250, "fall_ps": 250}),
        ("T1", "tline", {"diff": True, "zdiff_ohm": 100, "zcomm_ohm": 30, "length_mm": 150,
                         "eps_eff": 3.6, "loss_db_per_mm": 0.008, "loss_at_ghz": 1}),
        ("RX", "receiver", {"diff": True, "r_diff_ohm": 100, "c_in_pf": 1.5,
                            "vth_diff_v": 0.1}),
    ]
    stimulus = {"kind": "prbs", "bit_rate_mbps": 800, "prbs_order": 7, "n_bits": 127}
    return {
        "README.md": """# LVDS link

The starting point of the differential eye tutorial: the same circuit as
*New > LVDS point to point* in FYSA. A 100 ohm pair, 150 mm long, PRBS7 at
800 Mb/s.
""",
        "LVDS_Link.whatif": topology("LVDS link", stimulus, blocks,
                                     [["TX.out", "T1.a"], ["T1.b", "RX.in"]]),
    }


def ibis_link() -> dict[str, str]:
    buffer = {"source": "ibis", "ibis_file": IBIS}
    blocks = [
        ("U1", "driver", {**buffer, "ibis_model": "CMOS18_25OHM"}),
        ("T1", "tline", LINE),
        ("U2", "receiver", {**buffer, "ibis_model": "CMOS18_IN"}),
    ]
    return {
        "README.md": f"""# IBIS link

`{IBIS}` holds made-up 1.8 V CMOS and LVDS buffers for learning FYSA. They
describe no real part, so do not use them to judge a design.
`IBIS_Link.whatif` is the finished circuit of the tutorial. Keep both files
in one folder.
""",
        IBIS: ibis(),
        "IBIS_Link.whatif": topology("IBIS link", STEP, blocks,
                                     [["U1.out", "T1.a"], ["T1.b", "U2.in"]]),
    }


# --- the I2C board ----------------------------------------------------------------------

I2C_HEAD = """(kicad_pcb (version 20240108) (generator "pcbnew") (generator_version "8.0")
  (general (thickness 1.6) (legacy_teardrops no))
  (paper "A4")
  (title_block (title "FYSA I2C board") (comment 1 "Made up for a tutorial; not built or measured"))
  (layers
    (0 "F.Cu" signal)
    (1 "In1.Cu" power)
    (2 "In2.Cu" power)
    (31 "B.Cu" signal)
    (35 "F.Paste" user)
    (37 "F.SilkS" user "F.Silkscreen")
    (38 "B.Mask" user)
    (39 "F.Mask" user)
    (44 "Edge.Cuts" user)
    (49 "F.Fab" user)
  )
  (setup (stackup
    (layer "F.Mask" (type "Top Solder Mask") (thickness 0.01) (material "Solder mask") (epsilon_r 3.5) (loss_tangent 0.02))
    (layer "F.Cu" (type "copper") (thickness 0.035))
    (layer "dielectric 1" (type "prepreg") (thickness 0.12) (material "FR4") (epsilon_r 4.2) (loss_tangent 0.015))
    (layer "In1.Cu" (type "copper") (thickness 0.035))
    (layer "dielectric 2" (type "core") (thickness 1.2) (material "FR4") (epsilon_r 4.4) (loss_tangent 0.015))
    (layer "In2.Cu" (type "copper") (thickness 0.035))
    (layer "dielectric 3" (type "prepreg") (thickness 0.12) (material "FR4") (epsilon_r 4.2) (loss_tangent 0.015))
    (layer "B.Cu" (type "copper") (thickness 0.035))
    (layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.01) (material "Solder mask") (epsilon_r 3.5) (loss_tangent 0.02))
  ) (pad_to_mask_clearance 0))
"""
I2C_NETS = ("", "GND", "+3V3", "I2C1_SCL", "I2C1_SDA")
SCL_Y, SDA_Y = 121.0, 129.0


def i2c_board() -> dict[str, str]:
    """A controller, three devices, two pull-ups and a connector on one bus.
    SCL runs above the parts and SDA below. Each part has simplified pads."""
    out = [f'  (net {i} "{n}")' for i, n in enumerate(I2C_NETS)]
    ids = iter(range(10**6))
    vias = []

    def uid() -> str:
        return f'(uuid "{uuid5(NAMESPACE_URL, f"fysa-i2c-board/{next(ids)}")}")'

    def track(a, b, net: str, width: float = 0.2) -> None:
        out.append(f"  (segment (start {a[0]:g} {a[1]:g}) (end {b[0]:g} {b[1]:g}) (width {width:g}) "
                   f'(layer "F.Cu") (net {I2C_NETS.index(net)}) {uid()})')

    def part(ref: str, value: str, x: float, y: float, size, pads, text_y: float) -> None:
        w, h = size[0] / 2, size[1] / 2
        font = "(effects (font (size 1 1) (thickness 0.15)))"
        out.append(f'  (footprint "I2C_Board:{ref}" (layer "F.Cu") {uid()} (at {x:g} {y:g})')
        out.append(f'    (property "Reference" "{ref}" (at 0 {-text_y:g} 0) (layer "F.SilkS") {uid()} {font})')
        out.append(f'    (property "Value" "{value}" (at 0 {text_y:g} 0) (layer "F.Fab") {uid()} {font})')
        out.append("    (attr smd)")
        out.append(f"    (fp_rect (start {-w:g} {-h:g}) (end {w:g} {h:g}) (stroke (width 0.1) (type solid)) "
                   f'(fill none) (layer "F.Fab") {uid()})')
        for number, px, py, net in pads:
            out.append(f'    (pad "{number}" smd rect (at {px:g} {py:g}) (size 0.9 0.9) '
                       f'(layers "F.Cu" "F.Paste" "F.Mask") (net {I2C_NETS.index(net)} "{net}") {uid()})')
        out.append("  )")
        for _number, px, py, net in pads:
            at = (x + px, y + py)
            if net in ("GND", "+3V3"):              # a via to its plane, away from the part
                step = (0.0, -1.2 if py < 0 else 1.2) if px == 0 else (-1.2 if px < 0 else 1.2, 0.0)
                to = (at[0] + step[0], at[1] + step[1])
                track(at, to, net, 0.3)
                vias.append((*to, net))
                out.append(f"  (via (at {to[0]:g} {to[1]:g}) (size 0.6) (drill 0.3) "
                           f'(layers "F.Cu" "B.Cu") (net {I2C_NETS.index(net)}) {uid()})')
            else:
                track(at, (at[0], SCL_Y if net == "I2C1_SCL" else SDA_Y), net)

    def chip(ref, value, x, scl, sda, vdd, gnd, w=4.0) -> None:
        part(ref, value, x, 125, (w, 4), [
            (scl, 0, -2.4, "I2C1_SCL"), (sda, 0, 2.4, "I2C1_SDA"),
            (vdd, w / 2 + 0.4, 0, "+3V3"), (gnd, -w / 2 - 0.4, 0, "GND")], 0.8)

    chip("U1", "STM32G473", 110, "1", "2", "3", "4", 7.0)
    chip("U2", "M24128", 150, "6", "5", "8", "4")
    chip("U3", "LM73", 190, "4", "6", "3", "2")
    chip("U4", "SENSOR", 225, "1", "2", "3", "4")
    chip("J1", "Sensor cable", 250, "1", "2", "3", "4")
    part("R1", "10k", 130, 118, (0.8, 1.6), [("1", 0, 0.8, "I2C1_SCL"), ("2", 0, -0.8, "+3V3")], 4)
    part("R2", "10k", 130, 132, (0.8, 1.6), [("1", 0, -0.8, "I2C1_SDA"), ("2", 0, 0.8, "+3V3")], 4)
    track((110, SCL_Y), (250, SCL_Y), "I2C1_SCL")
    track((110, SDA_Y), (250, SDA_Y), "I2C1_SDA")
    out.append('  (gr_rect (start 100 107) (end 260 143) (stroke (width 0.1) (type solid)) (fill none) '
               f'(layer "Edge.Cuts") {uid()})')
    left, right, top, bottom = 100.5, 259.5, 107.5, 142.5
    box = [(left, top), (right, top), (right, bottom), (left, bottom)]
    for layer, net in (("In1.Cu", "GND"), ("In2.Cu", "+3V3")):
        # Clear the other net's vias. A cut of no width joins each hole to an edge, and
        # the hole runs the other way round from the outline.
        cuts = {top: [], bottom: []}
        for vx, vy, vnet in vias:
            if vnet != net:
                cuts[top if vy <= 125 else bottom].append((vx, vy))
        fill = [box[0]]
        for edge_y, order in ((top, sorted(cuts[top])), (bottom, sorted(cuts[bottom])[::-1])):
            for vx, vy in order:
                r = 0.6 if edge_y == top else -0.6
                fill += [(vx, edge_y), (vx, vy - r), (vx - r, vy - r), (vx - r, vy + r),
                         (vx + r, vy + r), (vx + r, vy - r), (vx, vy - r), (vx, edge_y)]
            fill += box[1:3] if edge_y == top else box[3:]
        outline, filled = (" ".join(f"(xy {px:g} {py:g})" for px, py in q) for q in (box, fill))
        out.append(f'  (zone (net {I2C_NETS.index(net)}) (net_name "{net}") (layer "{layer}") {uid()} '
                   "(hatch edge 0.5) (connect_pads yes (clearance 0.2)) (min_thickness 0.2) "
                   f"(fill yes (thermal_gap 0.3) (thermal_bridge_width 0.3)) (polygon (pts {outline})) "
                   f'(filled_polygon (layer "{layer}") (pts {filled})))')
    return {
        "README.md": """# I2C board

A made-up board for the FYSA I2C tutorial. It was not built or measured.

A 3.3 V controller, an EEPROM, a temperature sensor and a sensor with no known
part number share one I2C bus, with 10 kohm pull-ups and a connector for a
cable. The footprints are simplified. Open `I2C_Board.kicad_pcb` in FYSA.
""",
        "I2C_Board.kicad_pcb": I2C_HEAD + "\n".join(out) + "\n)\n",
        "I2C_Board.kicad_pro": json.dumps({
            "board": {"design_settings": {"defaults": {}}},
            "meta": {"filename": "I2C_Board.kicad_pro", "version": 1},
            "net_settings": {"classes": [{
                "name": "Default", "clearance": 0.15, "track_width": 0.2, "via_diameter": 0.6,
                "via_drill": 0.3, "diff_pair_width": 0.15, "diff_pair_gap": 0.25}],
                "meta": {"version": 3}}}, indent=2) + "\n",
    }


# --- the archives ----------------------------------------------------------------------


def committed(repo: Path, path: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(repo), "show", f"HEAD:{path}"], check=True, capture_output=True
    ).stdout


def write(name: str, files: dict[str, bytes], legal: dict[str, bytes]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUT / f"{name}.zip", "w", ZIP_DEFLATED) as z:
        for path, content in [
            *((f"ExampleDesigns/{name}/{k}", v) for k, v in files.items()),
            *legal.items(),
        ]:
            info = ZipInfo(path, (2026, 1, 1, 0, 0, 0))  # the same bytes on every run
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, content)
    print(name, len(files), "files")


def main(repo: Path) -> None:
    legal = {n: committed(repo, n) for n in ("LICENSE", "NOTICE")}
    made = {"First_Link": first_link(), "LVDS_Link": lvds_link(), "IBIS_Link": ibis_link(),
            "I2C_Board": i2c_board()}
    for name, files in made.items():
        write(name, {k: v.encode("ascii") for k, v in files.items()}, legal)
    folder = "ExampleDesigns/Demo_Board/"
    tracked = subprocess.run(
        ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "HEAD", folder],
        check=True, capture_output=True, text=True,
    ).stdout.splitlines()
    write("Demo_Board", {p.removeprefix(folder): committed(repo, p) for p in tracked}, legal)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
