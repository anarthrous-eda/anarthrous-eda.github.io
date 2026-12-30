"""Capture the Transient Simulator pictures of the FYSA docs from the Via transition example.

Run with FYSA's Python environment and pass the FYSA checkout as the argument.
Settings go in a temporary folder and nothing is shown on screen. The highlight
rectangles for the Markdown are printed. The script stops if the peak plane
voltages no longer match the tutorial.
"""
from __future__ import annotations

from pathlib import Path
import sys

import capture_fysa_routed as routed
from capture_fysa_routed import area, pump, save
import numpy as np

#: Peak at P1 in SI Lab without and with four return vias, as in the tutorial.
PEAK_MV = {"none": 120.0, "four": 21.0}


def run(dialog, seconds=100):
    dialog.run_button.click()
    if not dialog.runner.wait(seconds) or dialog.output is None:
        raise RuntimeError(f"The run failed: {dialog.status.text()}")
    dialog._pause()


def check_peak(dialog, case):
    peak = 1e3 * float(np.max(np.abs(dialog.output.volts["Planes 1"])))
    print(case, f"{peak:.2f} mV")
    if abs(peak - PEAK_MV[case]) > 0.15:
        raise ValueError(f"The tutorial gives {PEAK_MV[case]} mV for {case}")


def settings_tab(dialog, index):
    dialog.setup.setCurrentIndex(index)
    pump(200)
    bar = dialog.setup.tabBar()
    rect = bar.tabRect(index)
    rect.moveTopLeft(bar.mapTo(dialog, rect.topLeft()))
    return rect


def solver(dialog):
    """The Solver label and its list."""
    from PySide6.QtWidgets import QLabel

    label = next(w for w in dialog.source_bar.findChildren(QLabel) if w.text() == "Solver")
    return area(dialog, label).united(area(dialog, dialog.engine)).adjusted(-4, -2, 4, 2)


def capture(_win):
    from fysa.prelayout.topology import Topology
    from fysa.transient_run import COMPARE, FDTD
    from fysa.viewer.prelayout.window import PrelayoutWindow

    lab = PrelayoutWindow()
    path = Path(sys.argv[1]).resolve() / "ExampleDesigns/Via_Transition/Via_Transition.whatif"
    lab.set_topology(Topology.load(path), path=None)
    dialog = lab.open_transient()
    dialog.resize(1390, 856)
    setup = dialog.setup
    for widget, value in ((setup.duration, 1), (setup.dt, 2), (setup.low, 0), (setup.high, 2),
                          (setup.delay, 50), (setup.rise, 40), (setup.fall, 40),
                          (setup.pulse_width, 100)):
        widget.setValue(value)
    setup.source.setCurrentIndex(setup.source.findData("pulse"))
    dialog.engine.setCurrentText(FDTD)
    ticks = area(dialog, setup.replay).united(area(dialog, setup.fine)).adjusted(-3, -2, 3, 2)
    save(dialog, "transient-solver", None, [solver(dialog), ticks])

    run(dialog)
    check_peak(dialog, "none")
    dialog.channel.setCurrentText("E + surface current")
    dialog.section.setCurrentText("L2 inner")
    dialog.pin.setChecked(True)
    setup.mode.setCurrentIndex(setup.mode.findData(4))
    setup.radius.setValue(1.2)
    run(dialog)
    check_peak(dialog, "four")
    dialog._seek(309e-12)
    settings_tab(dialog, 1)
    form = setup.via_form
    stitching = area(dialog, form.labelForField(setup.mode)).united(area(dialog, setup.mode))
    stitching = stitching.united(area(dialog, setup.radius)).adjusted(-3, -2, 3, 2)
    save(dialog, "transient-silab", None, [
        stitching, area(dialog, dialog.pin, 2), area(dialog, dialog.channel, 2).united(
            area(dialog, dialog.section, 2))])

    dialog.pin.setChecked(False)
    setup.mode.setCurrentIndex(setup.mode.findData(-1))
    dialog.engine.setCurrentText(COMPARE)
    settings_tab(dialog, 0)
    run(dialog)
    row = next(i for i, case in enumerate(dialog.output.cases) if case.name == "4 stitches")
    rect = dialog.table.visualItemRect(dialog.table.item(row, 0)).united(
        dialog.table.visualItemRect(dialog.table.item(row, 7)))
    rect.moveTopLeft(dialog.table.viewport().mapTo(dialog, rect.topLeft()))
    save(dialog, "transient-returns", None, [solver(dialog), rect.adjusted(-2, 0, 2, 0)])
    dialog.reject()
    lab.close()


if __name__ == "__main__":
    routed.main(Path(sys.argv[1]).resolve(), capture, "blue")
