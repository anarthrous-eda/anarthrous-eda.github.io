## Open the layout

Extract the [Windows release](https://github.com/anarthrous-eda/FYTA/releases/latest) to a writable folder and run **FYTA.exe**. Keep the application files together. Open a copy of your layout in a folder where FYTA can save its project file.

| What you have | Where to start |
| --- | --- |
| Altium | **File > Open Design** and select the `.PrjPcb` or `.PcbDoc`. |
| KiCad | **File > Open Design** and select the `.kicad_pro` or `.kicad_pcb`. |
| Allegro | **File > Open Design** and select the `.brd`. Check the default stackup against the fabrication drawing. |
| Gerber and drill files | **File > Open Gerber Design** then **File > Import > Pick-and-Place** for the parts. |
| No layout yet | **File > New Sandbox Board**. Press **E** for editor mode and **P** to place a part. |

FYTA saves the setup beside the board in a `.fyta` file. Use **File > Save Project As** to keep a separate version before making changes.

## Check the stackup

Open **Stackup**. Check the layer order, copper thicknesses and distances between layers. Use the fabricator's figures where available. A plane close to a hot part can spread heat very differently from an identical plane further away.

## Enter the heat load

On **Parts**, enter each part's loss in the **Power** column. For example, a linear regulator delivering 0.5 A at 5 V from a 12 V supply dissipates approximately **3.5 W**. Its load receives another 2.5 W. Enter only the 3.5 W in the regulator's row.

- Type `350mW` or `0.35` for a 350 mW loss.
- Check the total against your expected board losses.
- Select a package or enter its junction-to-board and junction-to-case thermal resistances. Use the component data sheet for **Tj max**.

If you know the input and output currents, [calculate the regulator’s loss from its supply rails](../../tutorials/regulator-loss/). If the data sheet gives only θJA, [check what the test board contributes](../../tutorials/junction-to-ambient/) before choosing a package model.

## Choose the cooling conditions

On **Conditions**, set the ambient temperature and orientation under **Surroundings**. Choose still or moving air under **Convection**. Start with **Correlations (fast)** on the **Air model** page.

Open **Checklist**. Follow **Fix on** for each high-priority issue and review assumptions about materials, vias and cooling. Press **F5** and [check the results](../temperatures/).
