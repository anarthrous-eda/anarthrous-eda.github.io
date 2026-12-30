"""Capture the pictures of the routed signal tutorial from FYSA and its Demo Board.

Run with FYSA's Python environment and pass the FYSA checkout as the argument.
Settings and the copy of the board go in a temporary folder. Nothing is shown
on screen. The script stops without writing the slider pictures if the
overshoot no longer matches the tutorial.
"""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

os.environ["QT_SCALE_FACTOR"] = "1"
sys.dont_write_bytecode = True

from PySide6.QtCore import QEventLoop, QPoint, QRect, QSettings, Qt, QTimer
from PySide6.QtWidgets import QApplication, QWidget

MEDIA = Path(__file__).resolve().parents[1] / "assets/docs/fysa"
#: The probes in both slider pictures, with the colours each must have.
PROBES = {"U1_2.out": "#68bbff", "U2_4.in": "#ffae57"}
OVERSHOOT_MV = {"routed-wave": 1119.4, "routed-33r": 1.1}
CURSOR_NS = 7.45


def pump(ms):
    """Run the event loop. QTest.qWait would block FYSA's solver threads."""
    loop = QEventLoop()
    QTimer.singleShot(ms, loop.quit)
    loop.exec()


def area(root, widget, pad=0):
    return QRect(widget.mapTo(root, QPoint(0, 0)), widget.size()).adjusted(-pad, -pad, pad, pad)


def save(widget, name, rect=None, marks=()):
    """Save *widget* and print *marks* as percentages for the Markdown highlights."""
    pump(250)
    rect = rect or widget.rect()
    shot = widget.grab(rect)
    if not shot.save(str(MEDIA / f"{name}.png")):
        raise OSError(name)
    boxes = [" ".join(f"{v:.1f}" for v in (
        100 * (m.x() - rect.x()) / rect.width(), 100 * (m.y() - rect.y()) / rect.height(),
        100 * m.width() / rect.width(), 100 * m.height() / rect.height())) for m in marks]
    print(name, f"{shot.width()} x {shot.height()}", ",".join(boxes), flush=True)


def models_page(win):
    page = win.sim_setup
    win.tabs.setCurrentIndex(win._tab_simsetup)
    names = [page.pages.tabText(i) for i in range(page.pages.count())]
    page.pages.setCurrentIndex(names.index("Models"))
    pump(300)
    for w in win.findChildren(QWidget):
        if "toast" in type(w).__name__.lower():
            w.hide()
    pins = page.pins
    row = next(r for r in range(pins.rowCount()) if pins.item(r, 0).text() == "U1.2")
    if pins.item(row, 1).text() != "18" or pins.cellWidget(row, 3).currentText() != "driver":
        raise ValueError("Expected U1.2 to be an 18 ohm driver")
    bar = page.pages.tabBar()
    tab = bar.tabRect(names.index("Models"))
    models = QRect(bar.mapTo(win, tab.topLeft()), tab.size())
    save(win, "board-models", None,
         [models, area(win, page.parts, 1), area(win, pins, 1)])
    group = pins.parentWidget()
    cells = pins.viewport()
    box = pins.visualItemRect(pins.item(row, 1))
    mark = QRect(cells.mapTo(win, box.topLeft()), box.size())
    g = area(win, group)
    right = pins.mapTo(win, QPoint(pins.horizontalHeader().length(), 0)).x() + 24
    save(win, "board-pin-override", QRect(g.x(), g.y(), right - g.x(), g.height()), [mark])


def slider(win):
    from fysa.viewer.board_extraction import ExtractionDialog
    from fysa.viewer.prelayout.window import open_whatif_window

    dialog = ExtractionDialog(win, ["SPI_MOSI"], [])
    if dialog.pads.isChecked():
        raise ValueError("Expected Model surface pads to be off")
    dialog.show()
    dialog._advance()
    dialog.runner.wait(60)
    if dialog.topology is None:
        raise RuntimeError(f"The circuit was not extracted: {dialog.status.text()}")
    lab = open_whatif_window(topology=dialog.topology)
    dialog.close()
    lab.resize(1360, 860)
    lab.wait_idle()
    lab.workspace.inspector.setChecked(False)
    lab.view.modes.blocks.setChecked(False)
    pump(300)
    lab.results_pane.parentWidget().setSizes([160, 640])
    limits = plot_picture(lab, "routed-wave", None)

    wire = next(w for w in lab.topo.wires if "U1_2.out" in w)
    other = next(ref for ref in wire if ref != "U1_2.out")
    lab._on_insert("resistor", other, "U1_2.out", -100, 0)
    lab.wait_idle()
    resistor = next(b.id for b in lab.topo.blocks if b.type == "resistor")
    lab._on_param(resistor, "r_ohm", 33.0)
    lab.wait_idle()
    plot_picture(lab, "routed-33r", limits)


def plot_picture(lab, name, limits):
    # A selected block shows only its own probes, so nothing may stay selected.
    lab.scene.clearSelection()
    pump(300)
    probes = lab.results.probe_list
    for i in range(probes.count()):
        item = probes.item(i)
        item.setCheckState(Qt.CheckState.Checked if item.text() in PROBES
                           else Qt.CheckState.Unchecked)
    pump(200)
    row = lab.result.rows()[0]
    print(name, "overshoot", row["Overshoot mV"], "mV, flight", row["Flight ps"], "ps")
    if abs(float(row["Overshoot mV"]) - OVERSHOOT_MV[name]) > 0.05:
        raise ValueError("The overshoot no longer matches the tutorial")
    plot = lab.results.wave_plot
    axes = plot.axes()
    start = lab.result.cases[0].ui_s * 1e9
    xlim, ylim = limits or ((start - 0.5, start + 4), axes.get_ylim())
    axes.set_xlim(*xlim)
    axes.set_ylim(*ylim)
    from fysa.viewer.plot_data import Point
    plot._place(0, Point(CURSOR_NS, 0))
    plot.pin.setChecked(False)
    plot._read()
    plot.canvas.draw()
    drawn = {ln.get_label(): ln.get_color() for ln in axes.lines
             if not ln.get_label().startswith("_")}
    if drawn != PROBES:
        raise ValueError(f"Expected {PROBES}, drew {drawn}")
    print("  probes", drawn)
    save(plot, name)
    return xlim, ylim


def main(repo):
    sys.path.insert(0, str(repo))
    with TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        os.environ["LOCALAPPDATA"] = folder
        QSettings.setDefaultFormat(QSettings.Format.IniFormat)
        QSettings.setPath(QSettings.Format.IniFormat, QSettings.Scope.UserScope, folder)
        app = QApplication([])
        show = QWidget.show

        def hidden(w):
            if w.isWindow():
                w.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen, True)
            show(w)
        QWidget.show = hidden
        from fysa.viewer.live_theme import switch_theme
        from fysa.viewer.prefs import save_theme_mode
        from fysa.viewer.window import FysaWindow

        save_theme_mode("dark")
        switch_theme("dark")
        board = Path(folder) / "Demo_Board"
        shutil.copytree(repo / "ExampleDesigns/Demo_Board", board)
        win = FysaWindow()
        win.resize(1440, 860)
        win.show()
        win.open_design(board / "Demo_Board.kicad_pcb")
        if not win.wait_loaded(60000):
            raise RuntimeError("The Demo Board did not load")
        pump(500)
        models_page(win)
        slider(win)
        app.processEvents()
        sys.stdout.flush()
        shutil.rmtree(folder, ignore_errors=True)
        os._exit(0)      # skip the prompts for unsaved copies


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
