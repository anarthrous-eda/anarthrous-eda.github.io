"""Write the curves charted on FYSA's Verification pages.

    <FYSA folder>/.venv/Scripts/python _build/fysa_verification_data.py <FYSA folder> <ngspice CSV folder>

Run it with FYSA's own Python environment. The CSV folder is the --out folder of FYSA's
scripts/crosscheck_ngspice.py. Needs openEMS as installed by FYSA's Solve in 3D window.
"""

import json
import sys
import tempfile
from dataclasses import replace
from pathlib import Path

import numpy as np

fysa, csv = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out = Path(__file__).resolve().parents[1] / "_docs/fysa/verification/plots.json"
sys.path[:0] = [str(fysa), str(fysa / "scripts")]

import crosscheck_3d as cc  # noqa: E402
import validate_measured_microstrip as ms  # noqa: E402
from crosscheck_3d_structures import STRUCTURES  # noqa: E402
from fysa.sim.channel import export_sparams  # noqa: E402
from fysa.sim.settings import SimSettings  # noqa: E402
from fysa.solver2d.board_xsec import trace_impedance  # noqa: E402
from fysa.solver3d.install import find_solver  # noqa: E402
from fysa.solver3d.solve import solve_at  # noqa: E402
from fysa.solver3d.store import Store, find_targets, model_for  # noqa: E402


def points(x, y, nx=3, ny=4):
    return [[round(float(a), nx), round(float(b), ny)] for a, b in zip(x, y, strict=True)]


data = {}
net = ms.load_measured()
ghz = net.freqs_hz / 1e9
section = ms.fysa_section(net.freqs_hz)
data["measured"] = {
    "measured": points(ghz, ms.means(net.s)[1].real),
    "fysa": points(ghz, ms.means(section.s)[1].real),
}

wave = np.loadtxt(csv / "multidrop_live.csv", delimiter=",", skiprows=1)
wave = wave[(wave[:, 0] >= 20) & (wave[:, 0] <= 36)]
data["waveform"] = {
    "ngspice": points(wave[:, 0], wave[:, 1]),
    "fysa": points(wave[:, 0], wave[:, 2]),
}

f, s11, _, _ = cc.load_openems("via_through", "fine")
keep = (f >= 1e9) & (f <= 20e9)
board = cc.fysa_board(STRUCTURES["via_through"])
settings = SimSettings(via_unused_pads=False, losses=False, pads=False)
z = trace_impedance(board.stackup, 1, 0.4).z0


def via(chosen):
    s = export_sparams(board, ["SIG"], [("J1", "1"), ("J2", "1")], None, freqs=f, z_ref=z,
                       settings=chosen).s
    print("S11 dB, FYSA - reference, at 2, 5, 10, 20 GHz:", *(
        f"{20 * np.log10(abs(s[i, 0, 0] / s11[i])):+.1f}"
        for i in (int(abs(f - g * 1e9).argmin()) for g in (2, 5, 10, 20))),
        "RMS", round(float(np.sqrt(np.mean(abs(s[keep, 0, 0] - s11[keep]) ** 2))), 3))
    return points(f[keep] / 1e9, abs(s[keep, 0, 0] - s11[keep]), 2, 4)


with tempfile.TemporaryDirectory() as folder:
    store = board.__dict__["_store3d"] = Store(Path(folder))
    data["via"] = {"fast": via(replace(settings, use_3d=False))}
    target = find_targets(board, ["SIG"], settings, losses=False)[0]
    store.save(target, solve_at(model_for(board, target, settings), find_solver(), "normal"))
    data["via"]["solved"] = via(settings)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(data) + "\n", encoding="utf-8", newline="\n")
print({k: {n: len(v) for n, v in d.items()} for k, d in data.items()})
