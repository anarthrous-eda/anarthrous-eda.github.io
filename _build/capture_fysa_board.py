"""Capture the board and driver pictures of the FYSA docs from its example boards.

Run with FYSA's Python environment and pass the FYSA checkout as the argument.
Settings and the copies of the boards go in a temporary folder. Nothing is shown
on screen. The highlight rectangles for the Markdown are printed. Add names from
STEPS to take only those pictures.
"""
from __future__ import annotations

from pathlib import Path
import sys

import capture_fysa_routed as routed
from capture_fysa_routed import area, open_board, pump, save
from PySide6.QtCore import QPoint, QRect
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QWidget


def tidy(win):
    pump(300)
    for w in win.findChildren(QWidget):
        if "toast" in type(w).__name__.lower():
            w.hide()


def page(win, name):
    """Open a page of Simulation and return the rectangle of its tab."""
    pages = win.sim_setup.pages
    win.tabs.setCurrentIndex(win._tab_simsetup)
    names = [pages.tabText(i) for i in range(pages.count())]
    pages.setCurrentIndex(names.index(name))
    tidy(win)
    bar = pages.tabBar()
    tab = bar.tabRect(names.index(name))
    return QRect(bar.mapTo(win, tab.topLeft()), tab.size())


def board_tab(win):
    win._go_to_tab("Board")
    win._set_trace_panel(True)
    tidy(win)


def pick_pad(win, part, number):
    pin = next(p for p in win.board.component(part).pins if p.designator == number)
    win._on_canvas_click(pin.center.x, pin.center.y)
    pump(1500)
    if win.selected_pin is None or win.selected_pin.pin != number:
        raise ValueError(f"{part}.{number} was not selected")


def selection(win):
    """The Selection heading and what is under it."""
    buttons = area(win, win.btn_aggr).united(area(win, win.btn_vict)).united(area(win, win.btn_drv))
    return area(win, win.selection_section).united(buttons).adjusted(-3, -3, 84, 3)


def pin_pictures(win):
    board_tab(win)
    win.canvas.fit()
    pick_pad(win, "U1", "2")
    save(win, "board-pin", None, [selection(win)])

    # Driver opens the settings of the pin.
    win.btn_drv.click()
    tidy(win)
    drivers = win.sim_setup.drivers
    if drivers.panel.pin != ("U1", "2") or drivers.panel.mode() != "own_rc":
        raise ValueError("Expected the driver settings of U1.2 with its own resistance")
    if drivers.panel.pin_edits["r"].text() != "18":
        raise ValueError("Expected U1.2 to be an 18 ohm driver")
    tab = page(win, "Drivers and receivers")
    save(win, "board-driver-page", None,
         [tab, area(win, drivers.driver_box, 1), area(win, drivers.rx_box, 1)])
    save(win, "board-driver-model", area(win, drivers.driver_box, 4),
         [area(win, drivers.panel.model, 2), area(win, drivers.panel.pin_edits["r"], 2)])


def typed_pictures(win):
    drivers = win.sim_setup.drivers
    models = win.project.models
    before = dict(models)
    tab = page(win, "Drivers and receivers")
    drivers.show_pin("LINK_P", ("U1", "9"))
    drivers.panel.set_mode("own")
    tidy(win)
    save(win, "board-driver-pair", None, [area(win, drivers.driver_box, 1)])

    drivers.show_pin("SPI_SCK", ("U1", "1"))
    panel = drivers.panel
    panel.set_mode("own")
    panel.pattern.setCurrentIndex(panel.pattern.findText("Clock"))
    panel.rate.setText("25")
    panel.rate.editingFinished.emit()
    # The pair goes back to its default, so the list shows one typed driver.
    drivers.show_pin("LINK_P", ("U1", "9"))
    panel.set_mode("default")
    drivers.show_pin("SPI_SCK", ("U1", "1"))
    tidy(win)
    table = drivers.table
    row = next(r for r in range(table.rowCount()) if table.item(r, 0).text() == "SPI_SCK")
    cell = table.visualItemRect(table.item(row, 0)).united(
        table.visualItemRect(table.item(row, table.columnCount() - 1)))
    where = QRect(table.viewport().mapTo(win, cell.topLeft()), cell.size())
    save(win, "board-drivers", None, [tab, where, area(win, drivers.driver_box, 1)])
    win.project.models = before
    win.driver_setup_changed()


def parts_picture(win):
    tab = page(win, "Parts and power")
    save(win, "board-parts", None, [tab, area(win, win.sim_setup.parts, 1)])


def checklist_picture(win):
    win.tabs.setCurrentWidget(win.checklist)
    tidy(win)
    save(win, "board-checklist")


def route_picture(win):
    """The ring at the TDR peak after Via 1 of SPI_CS."""
    tab = win.imp_tab
    win._go_to_tab("Impedance")
    tab.compute()
    tab.wait()
    pump(300)
    tab.open_path("SPI_CS")
    tab.wait_path()
    pump(500)
    win.select("SPI_CS", "SPI_CS")
    p = tab.profile
    via = next(s for s in p.sections if s.kind == "via")
    after = (p.tdr_d > via.start_mm) & (p.tdr_d < via.end_mm + 5)
    at = float(p.tdr_d[after][p.tdr_z[after].argmax()])
    print("ring at", round(at, 2), "mm,", round(float(p.tdr_z[after].max()), 1), "ohm")
    win._go_to_tab("Board")
    win._set_trace_panel(False)
    win.canvas.fit()
    tidy(win)
    tab.probe_at(at)
    x, y, _layer = p.point_at(at)
    sx, sy = win.canvas.world_to_screen(x, y)
    c = win.canvas.mapTo(win, QPoint(int(sx), int(sy)))
    save(win, "route-board", None, [QRect(c.x() - 23, c.y() - 21, 46, 43)])
    tab.probe_at(-1.0)


def check_picture(win):
    tab = win.check_tab
    tab.run()
    for _ in range(120):
        pump(500)
        if tab.findings.table.rowCount():
            break
    pump(500)
    tab.findings.table.selectRow(0)
    pump(300)
    tab.board_btn.click()
    win._set_trace_panel(False)
    tidy(win)
    tab._on_pick()
    pump(500)
    save(win, "board-check-place")


def transient_picture(win):
    """The Simulate menu over the Via transition board, in the blue colours."""
    from fysa.viewer.live_theme import switch_theme

    switch_theme("dark", "blue")
    folder = Path(win.design).parents[1]
    open_board(win, folder / "Via_Transition/Via_Transition.kicad_pcb")
    win._go_to_tab("Board")
    win._set_trace_panel(False)
    win.features_section.set_expanded(False)
    win.select("VIA_TEST", "VIA_TEST")
    win.canvas.fit()
    tidy(win)
    bar = win.menuBar()
    action = next(a for a in bar.actions() if a.text().replace("&", "") == "Simulate")
    menu = action.menu()
    menu.ensurePolished()
    menu.resize(menu.sizeHint())
    menu.setActiveAction(win.transient_act)
    bar.setActiveAction(action)
    pump(300)
    menu.hide()
    at = QRect(bar.mapTo(win, bar.actionGeometry(action).topLeft()), bar.actionGeometry(action).size())
    shot = win.grab()
    painter = QPainter(shot)
    painter.drawPixmap(at.bottomLeft() + QPoint(0, 1), menu.grab())
    painter.end()
    if not shot.save(str(routed.MEDIA / "transient-board.png")):
        raise OSError("transient-board")
    print("transient-board", shot.width(), shot.height(), at, menu.size())


STEPS = {"pin": pin_pictures, "typed": typed_pictures, "parts": parts_picture,
         "checklist": checklist_picture, "route": route_picture, "check": check_picture,
         "transient": transient_picture}


def capture(win):
    for name in sys.argv[2:] or STEPS:
        win.clear_selection()
        STEPS[name](win)


if __name__ == "__main__":
    routed.main(Path(sys.argv[1]).resolve(), capture)
