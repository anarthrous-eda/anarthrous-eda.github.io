Start with one question you can check at two named pads. For example, **does U2 receive at least 4.970 V between pins 1 and 2 when it draws 1 A?** That gives you a source, a load, a return path and a pass criterion before you open the board.

## Choose an input

Make a working folder containing a single revision of the design. Include its schematic and the board with pours filled. For an existing analysis, open its saved project first so that you can see the previous assumptions.

| You have | Open in FYPA | What to check first |
| --- | --- | --- |
| KiCad design | `.kicad_pro` or `.kicad_pcb` | Matching schematic and filled zones |
| Altium design | `.PrjPcb` | Board selection and assembly variant |
| Fabrication artwork | **File > Import Gerber Files…** | Layer order and plated drill data |
| Saved analysis | `.fypa` | Linked design revision and active scenario |

On **Home**, select **FYPA DC** for steady voltage loss or **FYPA AC + DC** for both DC and impedance. Click **Open Design…** or use **Ctrl+O**. You can change mode from the menu bar later. AC settings stay in the project when you switch to DC.

![The two cards share the same board import. Choose AC + DC to include the capacitor and impedance tools.](home.png "5 19 43 62,51 19 45 62")

## Check what came in

For practice, extract the KiCad Sandbox ZIP and open the project in `ExampleDesigns/KiCad_Sandbox`. In **Properties**, look at the design report. Compare its counts and layer names with the PCB, starting with copper layers and vias. Two visible pads on the screen tell you little about the connection on the other side.

![This example has two copper layers and two plated connections between them.](stack.png "44 11 25 23,1 63 15 35")

Next, inspect **Topology**. Find the start of the supply, the load and their return. On this example U1 provides **5 V** and U2 draws **1 A**. On your own board, follow the [supply setup](../sources/) if there are no entries. Include components in series with the rail and account for any regulator in between.

## Run a baseline

In **Properties**, start with **Standard** quality. Use a known operating temperature and leave coupled heating off for the first calculation. Press **F5** and include the loads that draw current at the same time. Read **Design issues** before accepting the voltages.

On the example, open **Nodes** and subtract **U2-2** from **U2-1**. The result should be close to **4.982 V**, about **12 mV** above the exercise minimum. A result of exactly 5 V is a reason to check the load and connection points.

## Keep a repeatable project

Press **Ctrl+S**. Save the project with the solution when you need to reopen this result for review. Keep its linked design files together. Editor changes can also be remembered in a `.fypa-setup.json` file beside the design.

Record the revision, assembly, operating temperature, source range, active loads, mesh quality and two measurement pads. When the PCB changes, **Ctrl+R** reloads the design with the current setup. Recheck pad assignments before comparing with the old run. For a completely independent practice run, extract the example into another folder.
