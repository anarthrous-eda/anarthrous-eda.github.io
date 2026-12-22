"""Compare FYTA case tables with the two reports at the cited Git revision."""

import argparse
import re
import subprocess
import tomllib
from pathlib import Path

from verification import load_figures, substitute

FOLDER = Path(__file__).resolve().parents[1] / "_docs/fyta/verification"

# Source row prefixes and one-based data columns, in website order.
# A column may contain a reading followed by its error in parentheses.
ROWS = {
    "Temperature drop across the heat path": (["Bonded coin,", "Press-fit side wall, 0.5", "Press-fit side wall, 5"], [2, 1, 4]),
    "Spreading resistance": (["25 mm source on a 100 mm"], [2, 1]),
    "Plate temperature rise and laminate temperature difference": (["Slab,", "Two plies"], [2, 1]),
    "Base heat flow and mesh convergence": (["Fin, base heat (mesh " + a for a in ("0.5 ", "0.1 ", "0.02 ")], [1, 4]),
    "Radial heat flow at the hub": (["Annular fin"], [2, 1, 4]),
    "Centre and area-averaged temperature rise": (["Thin plate, mean", "Thin plate, centre"], [2, 1, 4]),
    "Mean rise at the first sheet": (["Thick disc, 1 sheet,", "Thick disc, 8 sheets, mesh 0.05",
                                      "Thick disc, 8 sheets, mesh 0.02", "Thick disc, 16"], [2, 1, 4]),
    "Localised heating on a two-layer board": (["Top peak,", "Top mean,", "Bottom peak,"], [1, 2, 4]),
    "Vertical plate": (["Vertical plate 2 W"], [2, 1]),
    "Nusselt number": (["2D heated cavity", "3D laminar channel"], [1, 2]),
    "Leads, exposed pads and vias": (["SOT-23-5 |", "SOIC-8 |", "TSSOP-20 |", "HTSSOP-16",
                                      "WQFN-16", "TO-252 (DPAK), no", "TO-263 (D2PAK), no"], [1, 2, 3]),
    "Junction temperature at four air speeds": (["Still (", "1 m/s", "2 m/s", "4 m/s"], [1, 3, 2]),
    "Errors across all fifteen junctions": (["Solved air, 2 mm", "Solved air, 0.5 mm", "Correlations |"], [1, 2, 3]),
    "Mean board temperature rise above ambient": (["0.03 W", "0.09 W", "0.18 W", "0.33 W"], [1, 2, 2]),
}


def numbers(cell):
    return re.findall(r"[+-]?[0-9]+(?:\.[0-9]+)?", cell.replace("\u2212", "-").replace("\u2013", "-"))


def expected(title, report):
    def row(prefix):
        line = next(line for line in report if line.startswith("| " + prefix))
        return line.split("|")[1:-1]

    if title == "Heat transfer by face":
        faces = [row(prefix)[1:] for prefix in ("Measured (W/", "FYTA, laminar", "FYTA, LVEL")]
        return [[numbers(cell)[0] for cell in face] for face in zip(*faces, strict=True)]
    prefixes, columns = ROWS[title]
    result = []
    for prefix in prefixes:
        cells = row(prefix)
        values = [numbers(cells[i])[0] for i in columns]
        if prefix == "2D heated cavity":
            values[0] = numbers(cells[3])[0]
        elif title == "Mean board temperature rise above ambient":
            values[-1] = numbers(cells[2])[-1]
        elif title == "Errors across all fifteen junctions":
            values.append(numbers(cells[3])[-1])
        result.append(values)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fyta", type=Path)
    args = parser.parse_args()
    figures = load_figures(FOLDER)
    revision = figures["version"]["commit"]
    reports = {}
    count = 0
    for page in sorted(FOLDER.glob("*.md")):
        text = substitute(page.read_text(encoding="utf-8"), figures)
        for block in re.findall(r"```case\n(.*?)```", text, re.S):
            case = tomllib.loads(block)
            source = case["source"]
            if source not in reports:
                reports[source] = subprocess.check_output(
                    ["git", "-C", str(args.fyta), "show", f"{revision}:{source}"]
                ).decode("utf-8").splitlines()
            wanted = expected(case["title"], reports[source])
            actual = [numbers(" ".join(row[1:])) for row in case["rows"]]
            if actual != wanted:
                raise SystemExit(f"{page.name}: {case['title']}\n{actual=}\n{wanted=}")
            count += len(actual)
    print(f"Checked {count} comparison rows against FYTA {revision[:8]}")


if __name__ == "__main__":
    main()
