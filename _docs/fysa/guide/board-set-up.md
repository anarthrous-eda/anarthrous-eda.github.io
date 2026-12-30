**Board mode** analyses the copper of a finished or part-routed design. FYSA reads the traces, vias and stackup, so you do not draw the line. To test a link before there is a board, use [SI Lab](../set-up-a-link/).

## Compare Board mode with SI Lab

| Task | Board mode | SI Lab |
| --- | --- | --- |
| Source of the line | Routing and stackup of your design | Values or a cross-section that you enter |
| Signals in one run | Every tagged signal and pair | One link |
| Ideal driver | Levels or swing, common mode, resistance, rise and fall in **Driver setup** or on **Drivers and receivers** | The same values on the driver block |
| IBIS model | Linear version of the buffer, or full tables with **Run Accurate** on **Signal Integrity** | Linear (**Live**) or full tables (**Accurate**) |
| Pattern | A clock or random data for each driver, else PRBS7 at the clock rate on **Signal Integrity**. PRBS7 to 15 on **All pairs** | Step, clock, PRBS or your own bits |
| Corners and value sweeps | One IBIS corner at a time with **Run Accurate**. Use a copy in SI Lab for sweeps | In the toolbar |
| Vias and plane gaps | From the copper, with an optional [3D solve](../board-vias/) | Via blocks that you describe |
| How to run | **Run**, when you are ready | After each edit, or **F5** |

## Open the design

1. On the FYSA start page, find **Board** and click **Open Design…**. You can also choose **File > Open Design** (**Ctrl+O**).
2. Select one of the files below.

| Source | File |
| --- | --- |
| Altium | `.PrjPcb` or `.PcbDoc` |
| KiCad | `.kicad_pcb` |
| Allegro | `.brd` |
| IPC-2581 | `.xml` |
| ODB++ | The `.tgz` or `.zip` job, or the file `matrix/matrix` in an unpacked job |

Use the native design file when you have it. IPC-2581 and ODB++ files have no schematic, and some do not include a complete stackup. The **Checklist** lists the thicknesses that FYSA had to assume. These two readers have been tested with only a few real files, so compare the result with your PCB editor before you rely on it.

To practise, click **Try an example board…** and choose **Demo board**. Its signals, pins and part data are already set.

FYSA does not change the design. It saves your setup in a `.fysa` file beside it.

## Clear the Checklist

Open **Checklist**. It lists what the design does not say and the default that FYSA uses instead.

![The tiles show which analyses are ready. Each row names the missing value and the tab where you set it.](board-checklist.png "0.4 13.8 39.1 7,0.4 24.2 98.8 6.6")

Work through the **high** and **medium** items first. Click **Open** on a row to go to the right tab. **Dismiss** an item when you accept its default.

## Tag the signals

A fast signal that can disturb others is an **aggressor**. A sensitive signal is a **victim**. The **Signal Integrity** tab checks the aggressors, so tag every fast single-ended signal that you want to check.

1. On **Board**, click a trace. Hold **Ctrl** to select several.
2. Press **A** for an aggressor or **V** for a victim. The buttons under **Selection** do the same.
3. For a large design, use **Simulation > Signals** to tag by net class or by a name pattern such as `SCLK*`.

Differential pairs do not need a tag for **Interfaces**. FYSA finds them from the design.

Next, [set the drivers and receivers](../board-signals/).
