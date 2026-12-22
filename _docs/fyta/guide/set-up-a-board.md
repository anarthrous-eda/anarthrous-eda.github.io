FYTA estimates the temperatures a board reaches when the heat it loses balances the heat it generates. Pick an operating condition you can describe in watts and degrees. A useful first question is whether U1 can dissipate **10 W continuously** in still air at **25 °C**. A short start-up pulse needs a different analysis.

## Open the layout

Use a [Windows build](https://github.com/anarthrous-eda/FYTA/releases) that includes **Compare on Board** in **Scenarios**. FYTA v1.5.0 predates Swipe. Extract the application to a writable folder, keep its files together and run **FYTA.exe**. Extract the example ZIP separately. For the worked check, use **Open Design** and select `ExampleDesigns/KiCad_QFN_10W/KiCad_QFN_10W.kicad_pcb`.

![Open Design reads an existing layout. Use New Sandbox Board when you only have a mechanical outline and a power estimate.](launcher.png "26.4 81 8.5 4.5,53 81 11.8 4.5")

| Starting point | What to open | First check |
| --- | --- | --- |
| Altium | **File > Open Design** with a `.PrjPcb` or `.PcbDoc` | Check the fitted parts for the intended variant. |
| KiCad | **File > Open Design** with a `.kicad_pro` or `.kicad_pcb` | Keep the schematic and models with the board. |
| Allegro | **File > Open Design** with a 16.0–17.5 `.brd` | Replace assumed layer thicknesses and materials using fabrication data. |
| Gerber and drill files | **File > Open Gerber Design** | Check each layer assignment, plated holes, outline and stackup before saving. |
| No layout | [Build a sandbox board](../sandbox-board/) | Estimate the size, plane coverage and positions of the hot parts. |

If the Gerbers contain no components, use **File > Import > Pick-and-Place**. Check a connector near one corner and a part on the opposite face against the drawing. If one lines up but the other does not, check units, origin, rotation and side before assigning any watts.

## Keep the starting setup

FYTA saves edits as you make them. For a CAD layout the default `.fyta` file sits beside the design. A sandbox board lives in its `.fyta` file.

- **Save Project As** (**Ctrl+Shift+S**) moves your work into a new setup. Give the QFN trial a name such as `U1-still-air.fyta`. The CAD layout stays where it is.
- **Save a Copy** takes a snapshot and leaves the current setup open.
- **Save** (**Ctrl+S**) tells you where the active setup was saved. Reopen that file to resume the trial.

For different operating conditions on the same board, keep a single working setup. Start with **Editing** set to **Base design**. Once you have a reference result, use [scenarios](../scenarios/) to try changes without overwriting it.

## Check the stackup

On **Board**, confirm the outline and layer order. The QFN has four copper layers, starting at **F.Cu** and ending at **B.Cu**. On **Stackup**, compare the spacing to the fabrication drawing. A thin dielectric between the package and a plane can change the result even when the total thickness is correct.

## Enter the heat load

On **Parts**, clear the filters. This board has nine parts. U1 alone dissipates **10 W** and has a **125 °C** junction limit. The capacitors have no assigned loss.

![The count includes C1 to C8. The power total at the top counts only U1. Check both before filtering the table.](qfn-base-parts.png "3.8 17.9 16 4.7,88.6 25.5 10.9 4.8,86.1 37.6 5.7 4.7,39.8 48.8 7.7 5.6")

For your own design, [enter the losses](../heat-loads/) at the operating point you chose. A regulator that supplies a load can pass much more power than it dissipates.

## Choose the cooling conditions

On **Conditions**, choose **Correlations (fast)**, horizontal with the components up, natural convection at **25 °C**, radiation on and **Standard** mesh quality. Review **Checklist** and press **F5**. For the example, keep the assumed materials and plating unchanged.

On **Temperatures**, expect a junction near **173.4 °C**. That exceeds the limit by **48.4 °C**. Keep this result as the reference.

## Try a change

In **Scenarios**, choose **New scenario…** and name it **Moving air**. In **Conditions > Convection**, set **Forced (moving air)** at **2 m/s** on both faces and press **F5**. Select **Moving air** and click **Compare on Board** to use **Swipe**. Follow the [first simulation](../../tutorials/first-simulation/index.html#compare-on-board-with-swipe) to check the readings or [try other cooling conditions](../surroundings/).
