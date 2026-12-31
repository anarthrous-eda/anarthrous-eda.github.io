"""Write the FYSA tutorial downloads in assets/docs/fysa/examples.

    python _build/make_fysa_examples.py ../FYSA
    python _build/make_fysa_examples.py ../../FYSA --via-only

The first, LVDS and IBIS links are made up for the tutorials. The demo board,
I2C board, three via transition boards and circuits, LICENSE and NOTICE come from
the last commit of the FYSA checkout given.
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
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
tutorial. Open a file with *File > Open...* in the SI Lab window.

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


# --- the archives ----------------------------------------------------------------------


def committed(repo: Path, path: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(repo), "show", f"HEAD:{path}"], check=True, capture_output=True
    ).stdout


def write(name: str, files: dict[str, bytes], legal: dict[str, bytes]) -> None:
    write_bundle(name, {f"{name}/{k}": v for k, v in files.items()}, legal)


def write_bundle(name: str, files: dict[str, bytes], legal: dict[str, bytes]) -> None:
    """Paths in files are relative to ExampleDesigns, including the project folder."""
    OUT.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUT / f"{name}.zip", "w", ZIP_DEFLATED) as z:
        for path, content in [
            *((f"ExampleDesigns/{k}", v) for k, v in files.items()),
            *legal.items(),
        ]:
            info = ZipInfo(path, (2026, 1, 1, 0, 0, 0))  # the same bytes on every run
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, content)
    print(name, len(files), "files")


def main(repo: Path, *, via_only: bool = False) -> None:
    legal = {n: committed(repo, n) for n in ("LICENSE", "NOTICE")}
    # Retain the original download URL and project path alongside the two new designs.
    projects = ("Via_Transition", "Via_Transition_One_Return", "Via_Transition_Four_Returns")
    paths = (f"{p}/{p}.{ext}" for p in projects for ext in ("kicad_pcb", "example.fysa", "whatif"))
    write_bundle("Via_Transition", {p: committed(repo, f"ExampleDesigns/{p}") for p in paths}, legal)
    if via_only:
        return

    made = {"First_Link": first_link(), "LVDS_Link": lvds_link(), "IBIS_Link": ibis_link()}
    for name, files in made.items():
        write(name, {k: v.encode("ascii") for k, v in files.items()}, legal)
    for name in ("Demo_Board", "I2C_Board"):
        folder = f"ExampleDesigns/{name}/"
        tracked = subprocess.run(
            ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "HEAD", folder],
            check=True, capture_output=True, text=True,
        ).stdout.splitlines()
        if not tracked:
            raise ValueError(f"FYSA checkout has no tracked files under {folder}")
        write(name, {p.removeprefix(folder): committed(repo, p) for p in tracked}, legal)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build FYSA tutorial archives.")
    parser.add_argument("repo", type=Path, help="FYSA source checkout")
    parser.add_argument("--via-only", action="store_true", help="Only refresh Via_Transition.zip")
    args = parser.parse_args()
    main(args.repo, via_only=args.via_only)
