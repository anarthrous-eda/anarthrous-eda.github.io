## Analytical reference for the two-ply laminate

For the [two-ply laminate](../conduction/), the applied heat flux is 2 W / (0.04 m × 0.04 m) = 1,250 W/m². The combined area-specific thermal resistance is (0.0015 / 0.3 + 0.0002 / 0.8) m²·K/W. Their product gives a through-thickness temperature difference of **6.5625 K**, independent of ambient temperature.

## Vented module simulation

1. Download the example from the [vented module tutorial](../../tutorials/vented-module/). Retain the specified vent openings and ambient temperature of 24 °C.
2. Solve the base design. On **Temperatures**, subtract ambient temperature from the F.Cu mean. The expected rise is approximately 55.5 K.
3. Select the 0.09 W scenario and repeat the calculation. The expected rise is approximately 25.4 K. The [sensor averages](../module/) use a different sampling method.

## Reference calculations and test commands

Run the following commands from a local checkout of the [reference FYTA revision](https://github.com/anarthrous-eda/FYTA/tree/{{version.commit}}) with the project dependencies installed.

```text
uv run python tools/validation_numbers.py
uv run pytest tests/test_fem_closed_form.py tests/test_convection.py tests/test_jedec.py
```

The first command includes the FYPA cross-check. The [validation report](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/docs/validation-report.md) documents the experimental references and modelling assumptions. Run each study separately in a working copy because the scripts can update the stored results.

```text
uv run python -m studies.meinders_cube.run
uv run python -m studies.eveloy_semi.run
uv run python -m studies.eveloy_populated.run
uv run python -m studies.vented_chassis.run
```

## WQFN-16 via and mesh check

The [package comparison](../packages/index.html#wqfn-16-sensitivity-to-thermal-vias) uses the DRV8833 in the 4 mm WQFN-16 package. The downloadable JEDEC tutorial uses the HTSSOP-16 version. To repeat the WQFN-16 runs, start `uv run python` in the [reference FYTA checkout](https://github.com/anarthrous-eda/FYTA/tree/{{version.commit}}) and paste the code below. It builds the boards in memory.

The [validation report’s Ψ table](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/docs/validation.md#ψjb-and-ψjt-on-the-same-board) still lists **25.4 K/W** for the four-via WQFN-16. That result predates changes to [heat spreading in the laminate](https://github.com/anarthrous-eda/FYTA/commit/09b5f36871b837275e252b1f3669c063e888a8ce) and [convection from the package](https://github.com/anarthrous-eda/FYTA/commit/51606fba7371537a8c338038a990419a2a7c7d6a). The code at the reference revision gives **28.73 K/W** with the same board.

```python
from dataclasses import replace
from unittest.mock import patch
from fyta.analysis import run_analysis
from fyta.copper import build_copper
from fyta.settings import ThermalSettings
from tests.jedec_board import LANDS, jedec_board

package = "WQFN-16 4x4"
power = 40 / 37.2
parts = {"U1": {"package": package, "power_w": power}}

def report(board, mesh="standard", exposed=True):
    settings = ThermalSettings(ambient_c=25, orientation="horizontal",
                               h_mode="natural", radiation=True,
                               mesh_quality=mesh, exposed_pad_path=exposed)
    analysis = run_analysis(board, build_copper(board).shapes, None,
                            settings=settings, part_setups=parts)
    row, = analysis.part_rows
    assert analysis.result.converged and row.board_edge_on == "pad"
    tj, tref = row.t_junction_c, row.t_board_edge_c
    theta = (tj - settings.ambient_c) / row.power_w
    assert abs(row.psi_jb - (tj - tref) / row.power_w) < 1e-8
    path = "exposed" if exposed else "all pads"
    print(board.extract.pads[-1].width_mm, len(board.extract.vias), mesh, path,
          f"{theta:.2f} {row.psi_jb:.2f} {tj:.2f} {tref:.2f}")

base = jedec_board(package)
lands, _ = LANDS[package]
larger = lands[:-1] + [replace(lands[-1], w=2.8, h=2.8)]
with patch.dict(LANDS, {package: (larger, True)}):
    nine = jedec_board(package)

# Keep the baseline via positions under the larger copper land.
four = jedec_board(package)
four.extract = replace(four.extract, pads=nine.extract.pads)
assert len(base.extract.vias) == 4 and len(nine.extract.vias) == 9
assert four.extract.vias == base.extract.vias
print("Land (mm), vias, mesh, path, thetaJA, psiJB, Tj, Tref")
report(base)
report(base, "fine")
report(four)
report(nine)
report(base, exposed=False)
```

The last four columns give θJA and ΨJB in K/W, then the junction and lead pad temperatures in °C. Compare the first four runs with the [layout results](../packages/index.html#junction-and-lead-pad-temperatures). The final run changes only the [package heat path](../packages/index.html#effect-of-the-package-model) on the original board.

For the baseline, the junction is 77.20 °C and the lead pad average is 46.30 °C. Dividing their difference by 1.075 W gives approximately **28.7 K/W**. The **T board** reading under the exposed pad is 73.48 °C. Use the lead pad average for ΨJB.

## LM1117 tab check

Use the [reference FYTA checkout](https://github.com/anarthrous-eda/FYTA/tree/{{version.commit}}) and start `uv run python`. The following code reproduces the [DPAK and D2PAK comparison](../packages/index.html#dpak-and-d2pak-tab-copper) in memory. **Set `vias=False` explicitly for the baseline.** The board generator defaults to a full via array for both packages.

- The baseline lands measure 6.2 × 5.8 mm and 10.8 × 9.0 mm. Power is 40 K divided by the data-sheet θJA for each package, about 0.887 W and 0.969 W respectively.
- For the TI examples, keep the tab edge furthest from the leads fixed and ignore the corner radii. The [NDP land](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=42) is 5.5 × 5.7 mm. The [KTT land](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=36) is 6.99 mm long and 8.33 mm wide, widening to 10.8 mm over the last 1.91 mm. The lead pads and traces stay in their FYTA positions.
- Each via has a 0.3 mm drill and 25 µm plating. The full arrays use 1.2 mm pitch. The final run adds a top-layer pour to the original DPAK land, extending away from the leads.

```python
from dataclasses import replace
from math import isclose
from fyta.analysis import run_analysis
from fyta.copper import build_copper
from fyta.importers.altium.extract import Pt2D
from fyta.settings import ThermalSettings
from fyta.thermal.materials import packages
from tests.design_builder import DesignBuilder
from tests.jedec_board import jedec_board

dpak, d2pak = "TO-252 (DPAK)", "TO-263 (D2PAK)"

def example_land(package):
    board = jedec_board(package, vias=False)
    pads = board.extract.pads
    tab = pads[-1]
    x, y = tab.center.x, tab.center.y + tab.height_mm / 2
    if package == dpak:
        new = replace(tab, center=Pt2D(x, y - 5.7/2),
                      width_mm=5.5, height_mm=5.7)
    else:
        a, b = 10.8/2, 8.33/2
        corners = [(-a, 0), (-a, 1.91), (-b, 1.91), (-b, 6.99),
                   (b, 6.99), (b, 1.91), (a, 1.91), (a, 0)]
        outline = tuple(Pt2D(x + dx, y - dy) for dx, dy in corners)
        new = replace(tab, center=Pt2D(x, y - 6.99/2), height_mm=6.99,
                      custom_outlines=((tab.layer_id, outline, ()),))
    board.extract = replace(board.extract, pads=pads[:-1] + (new,))
    return board

def one_via(package):
    board = jedec_board(package, vias=True)
    tab = board.extract.pads[-1]
    via = replace(board.extract.vias[0], center=tab.center)
    board.extract = replace(board.extract, vias=(via,))
    return board

def extra_copper():
    board = jedec_board(dpak, vias=False)
    tab = board.extract.pads[-1]
    x, y = tab.center.x, tab.center.y - tab.height_mm / 2
    pour = DesignBuilder().pour("EP", x - 5.4, y, x + 5.4, y + 9, layer=1)
    region = replace(pour.regions[0], net_index=tab.net_index)
    regions = board.extract.regions + (region,)
    board.extract = replace(board.extract, regions=regions)
    return board

def report(label, board, mesh="standard", exposed=True):
    package = board.extract.pcb_components[0].footprint
    power = 40 / packages()[package].theta_ja
    parts = {"U1": {"package": package, "power_w": power}}
    settings = ThermalSettings(ambient_c=25, orientation="horizontal",
                               h_mode="natural", radiation=True,
                               mesh_quality=mesh, exposed_pad_path=exposed)
    shapes = build_copper(board).shapes
    result = run_analysis(board, shapes, None, settings=settings, part_setups=parts)
    row, = result.part_rows
    assert result.result.converged and ("exposed pad" in row.level) == exposed
    assert isclose(row.to_board_w + row.to_case_w, power, rel_tol=1e-6)
    theta = (row.t_junction_c - 25) / power
    if label == "baseline":
        print(package, "tab rise per W", round((row.t_board_c - 25) / power, 2),
              "board share", f"{row.to_board_w / power:.1%}")
    print(label, len(board.extract.vias), f"{theta:.2f} {row.psi_jb:.2f}")

for package, count, area in [(dpak, 25, 31.35), (d2pak, 72, 62.9444)]:
    base = jedec_board(package, vias=False)
    array = jedec_board(package, vias=True)
    example = example_land(package)
    assert not base.extract.vias and len(array.extract.vias) == count
    assert isclose(build_copper(example).shapes[1, "EP"].area, area)
    report("baseline", base)
    report("fine", base, mesh="fine")
    report("example", example)
    report("single", one_via(package))
    report("array", array)
    report("all-pads", base, exposed=False)

poured = extra_copper()
assert isclose(build_copper(poured).shapes[1, "EP"].area, 97.2)
report("pour", poured)
```

Each run prints the label, via count, θJA and ΨJB in K/W. The baseline also reports the tab temperature rise per watt and the fraction of power entering the board. Compare the last run with the D2PAK baseline to check the effect of equal copper area.

**Board reference for ΨJB.** The no-via runs give 40.09 K/W for DPAK and 19.40 K/W for D2PAK, compared with [TI’s 29.4 and 23.2 K/W](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=4). The [older Ψ table](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/docs/validation.md#ψjb-and-ψjt-on-the-same-board) used full via arrays for both packages. Rerunning those arrays gives 12.30 and 7.70 K/W at the reference revision.
