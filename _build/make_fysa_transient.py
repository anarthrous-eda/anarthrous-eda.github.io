"""Render the comparison from FYSA's built-in 3D solver, using its Python environment.

    python _build/make_fysa_transient.py /path/to/FYSA

The regular website build uses only the checked-in outputs. A single indexed
PNG holds 121 equal-size XY sections per run, with one identical colour scale.
No field values are inferred from screenshots or the source video.
"""
import base64
import csv
import json
import os
from pathlib import Path
import sys
from threading import Event

import numpy as np

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtGui import QColor, QFont, QFontDatabase, QImage
from PySide6.QtWidgets import QApplication

MEDIA = Path(__file__).resolve().parents[1] / "assets/docs/fysa"
COLUMNS = 11
LIMIT = 240  # V/m at the top of the common linear display scale
STRIDE = 5   # sample sheet current every 5 XY cells
P1 = (21., 7.5)


def main(repo):
    sys.path.insert(0, str(repo))
    from fysa.prelayout.topology import Topology
    from fysa.prelayout.transient import Stimulus
    from fysa.transient import from_block
    from fysa.transient_run import Experiment, FDTD, run_experiment
    from fysa.viewer.transient_field import COMBINED, FieldView, _TABLES

    app = QApplication([])
    if sys.platform == "win32":
        QFontDatabase.addApplicationFont("C:/Windows/Fonts/segoeui.ttf")
        app.setFont(QFont("Segoe UI", 10))
    topo = Topology.load(repo / "ExampleDesigns/Via_Transition/Via_Transition.whatif")
    via = from_block(topo.block("V1"))
    assert (via.width_mm, via.height_mm, via.x_mm, via.y_mm) == (30., 15., 15., 7.5)
    source = Stimulus(kind="pulse", high_v=2., delay_s=50e-12, rise_s=40e-12,
                      fall_s=40e-12, width_s=100e-12, source_ohm=50.)
    probes = {"P1": P1}
    frames, records, cases = [], [], []
    view = FieldView()
    view.resize(784, 338)
    view.plane, view.field = "L2 inner", COMBINED
    # Use the desktop solver's own sheet mask, normal convention and coordinates.
    for count in (0, 4):
        t = via.ring(count, 1.2)
        job = Experiment(topo, t, "V1", source, probes, engine=FDTD, duration_s=1e-9,
                         dt_s=2e-12, load=50.)
        result = run_experiment(job, Event(), progress=lambda _: None)
        m = result.movie
        view.set_data(t, probes, movie=m)
        lo, hi = view._faces()
        mid = np.argmin(abs(m.z_mm - (lo + hi) / 2))
        face = np.searchsorted(m.z_mm, hi) - 1
        e = np.linalg.norm(m.e[:, mid], axis=-1)
        assert e.shape == (121, 50, 100)
        # Row zero of the texture is the board's local y = 0 edge.
        frames.append(np.rint(np.clip(e / LIMIT, 0, 1) * 255).astype("uint8"))
        currents = np.stack([view._current(h) for h in m.h[:, face]])
        if count == 0:
            times, clock = m.times_s, result.time
            threshold = .02 * np.linalg.norm(currents, axis=-1).max()
        view.frame = int(np.argmin(abs(times - 310e-12)))
        view.gain = float(e.max() / LIMIT)
        app.processEvents()
        still = "transient-four.png" if count else "card-transient.png"
        if not view.grab().save(str(MEDIA / still)):
            raise OSError("Could not render field preview")
        np.testing.assert_array_equal(times, m.times_s)
        np.testing.assert_array_equal(clock, result.time)
        # Byte zero suppresses arrows below the common threshold. Values 1..255
        # encode the angle of the actual local sheet current in the XY plane.
        k = currents[:, STRIDE//2::STRIDE, STRIDE//2::STRIDE]
        theta = np.arctan2(k[..., 1], k[..., 0])
        arrow = (np.rint(theta * (255 / (2 * np.pi))) % 255 + 1).astype("uint8")
        arrow[np.linalg.norm(k, axis=-1) < threshold] = 0
        mv = result.volts["Planes 1"] * 1000
        records.append(mv)
        peak = float(np.max(abs(mv)))
        print(count, "returns, peak at P1 (mV)", peak)
        cases.append(dict(returns=t.stitches, peak=round(peak, 2),
                          mv=mv.round(3).tolist(),
                          direction=base64.b64encode(arrow.tobytes()).decode("ascii")))
    # Make any future change in the underlying example visible at regeneration.
    np.testing.assert_allclose([c["peak"] for c in cases], [119.98, 21.02], atol=.05)
    grid = np.stack(frames).reshape(2, -1, COLUMNS, 50, 100)
    atlas = grid.transpose(0, 1, 3, 2, 4).copy().reshape(-1, COLUMNS * 100)
    image = QImage(atlas.data, atlas.shape[1], atlas.shape[0], atlas.strides[0],
                   QImage.Format.Format_Indexed8)
    image.setColorTable([QColor(*map(int, colour)).rgb() for colour in _TABLES[0]])
    if not image.save(str(MEDIA / "transient-fields.png")):
        raise OSError("Could not save field sections")
    data = dict(columns=COLUMNS, stride=STRIDE, probe=P1, limit=LIMIT,
                threshold=round(float(threshold), 5), cases=cases,
                time=(times * 1e12).round(3).tolist(),
                samples=np.searchsorted(clock, times).tolist())
    (MEDIA / "transient-data.js").write_text(
        "// Generated by _build/make_fysa_transient.py\nconst fysaTransient = "
        + json.dumps(data, separators=(",", ":")) + ";\n", encoding="utf-8", newline="\n")
    with (MEDIA / "transient-p1.csv").open("w", encoding="utf-8", newline="") as out:
        table = csv.writer(out, lineterminator="\n")
        table.writerow(["Time (ps)", "P1 no returns (mV)", "P1 four returns (mV)"])
        for row in zip(clock * 1e12, *records, strict=True):
            table.writerow([f"{x:.6f}" for x in row])


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
