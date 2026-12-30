"""Regenerate the FYSA Multiport PDN download and the two tutorials' curves.

    <FYSA>/.venv/Scripts/python _build/make_fysa_pdn.py <FYSA>

Use FYSA's Python environment and a clean FYSA checkout. The website build
uses the checked-in ZIP and JSON and does not need the solver.
"""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

from make_fysa_examples import OUT, committed, write

DATA = Path(__file__).resolve().parents[1] / "_docs/fysa/pdn-data.json"
NAME = "Multiport_PDN"
FOLDER = f"ExampleDesigns/{NAME}"
QUIET = "01_Quiet_Victim.whatif"
SWITCHING = "02_Simultaneous_Switching.whatif"


def unpack(repo, dest):
    """Use exactly the archived designs and their relative model paths for the runs."""
    names = (QUIET, SWITCHING, "README.md", "shared.ports.json", "shared.s3p", "switch.ibs")
    files = {name: committed(repo, f"{FOLDER}/{name}") for name in names}
    legal = {name: committed(repo, name) for name in ("LICENSE", "NOTICE")}
    write(NAME, files, legal)
    expected = {f"{FOLDER}/{name}": content for name, content in files.items()} | legal
    with ZipFile(OUT / f"{NAME}.zip") as archive:
        if archive.namelist() != list(expected):
            raise ValueError("Unexpected PDN archive contents")
        archive.extractall(dest)
    for path, content in expected.items():
        if (dest / path).read_bytes() != content:
            raise ValueError(f"Archive copy differs from FYSA HEAD for {path}")
    return dest / FOLDER


def run(path):
    from fysa.prelayout.run import simulate
    from fysa.prelayout.topology import Topology

    topo = Topology.load(path)
    if problems := topo.problems():
        raise ValueError(problems)
    cases = simulate(topo, engine="accurate").cases
    for case in cases:
        if case.error:
            raise RuntimeError(case.error)
        pdn = case.pdns["PDN1"]
        if case.case.corner != "typ" or pdn.ports != [1, 2, 3] or pdn.nominal_v != 1.8:
            raise ValueError(f"Check {path.name} settings against the tutorial")
    return cases


def samples(values, places=5):
    return (np.round(values, places) + 0.0).tolist()  # remove negative zero


def traces(case, window):
    pdn = case.pdns["PDN1"]
    droop = 1e3 * (pdn.nominal_v - pdn.supply_v)
    peaks = droop.argmax(axis=1)
    # Keep the full-run statistics even when viewing just the first few bits.
    # The visible peaks should agree to within a microvolt on each rail.
    np.testing.assert_allclose(droop[:, window].max(axis=1), droop.max(axis=1),
                               rtol=0, atol=0.001)
    return {
        "droop_mv": samples(droop[:, window]),
        "current_ma": samples(1e3 * pdn.currents_a[:, window]),
        "peak_mv": samples(droop.max(axis=1)),
        "peak_ns": samples(1e9 * case.t[peaks], 6),
    }


def quiet_data(case):
    pdn = case.pdns["PDN1"]
    z = pdn.z[:, 2, :2].T  # Z31 and Z32, observed at port 3
    return {
        "time_ns": samples(1e9 * case.t, 6),
        **traces(case, slice(None)),
        "frequency_hz": pdn.freqs_hz.tolist(),
        "z_mohm": samples(1e3 * np.abs(z)),
        "phase_deg": samples(np.angle(z, deg=True)),
    }


def switching_data(aligned, staggered):
    np.testing.assert_array_equal(aligned.t, staggered.t)
    # Retain every point through 28 ns, including two rising events and recovery.
    time = samples(1e9 * aligned.t, 6)
    window = slice(time.index(28.0) + 1)
    cases = []
    for case in (aligned, staggered):
        eye = next(m for m in case.metrics if m.probe == "RX1.in")
        ideal = case.ideal_metrics["RX1.in"]
        cases.append({
            "delay_ps": dict(case.case.values)["U2.delay_ps"],
            **traces(case, window),
            "eye_mv": round(1e3 * eye.eye_height_v, 5),
            "eye_ui": round(eye.eye_width_ui, 7),
            "ideal_eye_mv": round(1e3 * ideal.eye_height_v, 5),
            "ideal_eye_ui": round(ideal.eye_width_ui, 7),
        })
    limit = next(r.limit_v for r in aligned.rails if r.block == "VR3")
    return {"time_ns": time[window], "limit_mv": 1e3 * limit, "cases": cases}


def main(repo):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(repo))
    git = ["git", "-C", str(repo)]
    if subprocess.check_output(git + ["status", "--porcelain", "--", "fysa", FOLDER]):
        raise ValueError("Use a clean FYSA solver and Multiport_PDN checkout")
    revision = subprocess.check_output(git + ["rev-parse", "HEAD"], text=True).strip()
    with TemporaryDirectory() as temp:
        folder = unpack(repo, Path(temp))
        quiet, = run(folder / QUIET)
        data = {
            "revision": revision,
            "nominal_v": quiet.pdns["PDN1"].nominal_v,
            "quiet": quiet_data(quiet),
            "switching": switching_data(*run(folder / SWITCHING)),
        }
    DATA.write_bytes((json.dumps(data, separators=(",", ":"), allow_nan=False) + "\n").encode())
    print(DATA.name, revision, DATA.stat().st_size, "bytes")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
