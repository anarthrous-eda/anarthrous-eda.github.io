"""Capture SI Lab's actual widgets from the two packaged Multiport PDN designs.

Run with FYSA's Python environment and pass the FYSA checkout as the argument.
"""
from __future__ import annotations

import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ["QT_SCALE_FACTOR"] = "1"
sys.dont_write_bytecode = True

from PySide6.QtCore import QRect, QSettings
from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

MEDIA = Path(__file__).resolve().parents[1] / "assets/docs/fysa"


def capture(widget, name, rect=None):
    QTest.qWait(150)
    shot = widget.grab(rect or widget.rect())
    path = MEDIA / f"pdn-{name}.png"
    if not shot.save(str(path)):
        raise OSError(path)
    print(path.name, shot.width(), shot.height(), flush=True)


def setup(topo):
    from fysa.viewer.prelayout.window import open_whatif_window

    win = open_whatif_window(topology=topo)
    win.resize(1260, 828)
    QTest.qWait(100)
    row = win.view.parentWidget()
    win._open_inspector("PDN1")
    row.setSizes([0, 827, 425])
    QTest.qWait(100)
    win.view.fit()
    capture(row, "quiet-setup", QRect(win.view.x(), 0, row.width() - win.view.x(), row.height()))
    win.undo.setClean()
    win.setWindowModified(False)
    win.close()


def results(topo):
    from fysa.prelayout.run import simulate
    from fysa.viewer.prelayout.results import ResultsPanel

    run = simulate(topo, engine="accurate")
    for case in run.cases:
        if case.error:
            raise RuntimeError(case.error)
    thresholds = {m.probe: (m.vinh, m.vinl, m.diff) for m in run.cases[0].metrics}
    panel = ResultsPanel()
    panel.set_result(run, thresholds, list(thresholds))
    panel.resize(1160, 490)
    panel.show()
    QTest.qWait(100)
    return panel


def quiet(panel):
    pdn = panel.pdn_panel
    panel.tabs.setCurrentWidget(pdn)
    pdn.view.setCurrentText("Transfer matrix")
    pdn.mhz.setText("100")
    pdn.mhz.editingFinished.emit()
    pdn.table.setCurrentIndex(pdn.model.index(2, 0))
    if (pdn.observe.currentData(), pdn.source.currentData(), float(pdn.mhz.text())) != (3, 1, 100):
        raise ValueError("Expected the Z31 cell at 100 MHz")
    pdn.plot._landmark(float(pdn.mhz.text()))
    capture(panel, "quiet-matrix")
    pdn.view.setCurrentText("Supply voltage")
    pdn.plot.jump(0, 2, maximum=False, whole=True)
    capture(panel, "quiet-voltage")
    panel.close()


def switching(panel):
    panel.tabs.setCurrentWidget(panel.pdn_panel)
    panel.pdn_panel.view.setCurrentText("Port current")
    panel.set_case(1)
    # Zoom about a VR1 peak, then measure the adjacent VR2 peak in the visible range.
    plot = panel.pdn_panel.plot
    plot.jump(0, 0, maximum=True, whole=True)
    plot._zoom(0.02)
    plot.jump(1, 1, maximum=True)
    if len(plot.cursors) != 2 or abs(plot.cursors[1].x - plot.cursors[0].x - 1) > 0.02:
        raise ValueError("Expected the two current peaks to be 1 ns apart")
    capture(panel, "switching-current")
    panel.set_case(0)
    panel.tabs.setCurrentIndex(1)
    panel.eye_rx.setCurrentText("RX1.in")
    panel.compare_ideal.setChecked(True)
    if panel.eye_rx.currentText() != "RX1.in" or panel.ideal_eye_plot.isHidden():
        raise ValueError("Expected the RX1.in comparison with ideal supplies")
    capture(panel, "switching-eye")
    panel.tabs.setCurrentIndex(2)
    t = panel.table
    # Omit unrelated columns to fit the article. Keep all rows in their original order.
    columns = {"Case", "Receiver", "Result", "Eye height mV", "Eye width UI",
               "Supply droop mV", "Rail noise mV", "Rail limit mV", "PDN port"}
    headers = [t.horizontalHeaderItem(i).text() for i in range(t.columnCount())]
    if not columns.issubset(headers) or t.rowCount() != 10:
        raise ValueError("Check the switching table columns and sweep cases")
    for i, header in enumerate(headers):
        if header in columns:
            t.setColumnWidth(i, t.columnWidth(i) + 17)
        else:
            t.setColumnHidden(i, True)
    panel.resize(t.horizontalHeader().length() + t.verticalHeader().width() + 12, 399)
    QTest.qWait(100)
    # Exclude the machine-specific elapsed time below the table.
    bottom = t.mapTo(panel, t.rect().bottomLeft()).y()
    capture(panel, "switching-table", QRect(0, 0, panel.width(), bottom + 1))
    panel.close()


def main(repo):
    sys.path.insert(0, str(repo))
    app = QApplication([])
    if sys.platform == "win32":
        QFontDatabase.addApplicationFont("C:/Windows/Fonts/segoeui.ttf")
        QFontDatabase.addApplicationFont("C:/Windows/Fonts/seguisym.ttf")
        app.setFont(QFont(["Segoe UI", "Segoe UI Symbol"], 10))

    with TemporaryDirectory(dir=MEDIA) as settings:
        QSettings.setDefaultFormat(QSettings.Format.IniFormat)
        QSettings.setPath(QSettings.Format.IniFormat, QSettings.Scope.UserScope, settings)
        from fysa.prelayout.topology import Topology
        from fysa.viewer.fypa_copies.theme import apply_app_theme

        apply_app_theme(app, "dark")
        designs = repo / "ExampleDesigns/Multiport_PDN"
        first = Topology.load(designs / "01_Quiet_Victim.whatif")
        setup(first)
        quiet(results(first))
        switching(results(Topology.load(designs / "02_Simultaneous_Switching.whatif")))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
