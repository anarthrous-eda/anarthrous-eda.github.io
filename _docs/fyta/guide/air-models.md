Use the simplest model that can answer your question. When comparing two power estimates on an open board, a quick calculation of surface cooling is a useful start. When choosing which row should carry the hottest part, you also need to know what happens to the air between rows.

## Choose what to solve

Open **Conditions > Air model**. The icon beside **Run** also lets you switch models. The results caption identifies the model that produced the readings on screen. Check the active design before changing the model. A change to the base can invalidate all its scenario results.

| Question | Start with | Check |
| --- | --- | --- |
| What if a regulator loses another 0.5 W? | **Correlations (fast)** | Keep speed and orientation fixed while varying power. |
| Does warm air from one row reach the next? | **Solved air (CFD)** | Check inlet direction, the air region and the temperature along the flow. |
| What happens in a narrow channel? | **Solved air (CFD)** | Confirm that the grid resolves the passage and the channel ends are open as intended. |

Correlations estimate heat transfer at surfaces. Solved air calculates flow and temperature on a 3D grid and exchanges heat with the solid model until the board temperatures settle. The copper, laminate and vias still belong to the board mesh.

> If you import a surrounding 3D assembly, check the warning triangle by **Run**. When the surrounding assembly is active, FYTA uses correlations even if you selected solved air.

## Set an air grid

Extract the **15 PQFPs** download and open `Populated_15PQFP.kicad_pcb` alongside its supplied `.fyta`. Save a working copy. Confirm a vertical board, still air at **13.2 °C**, fifteen parts at **3 W** each, the supplied air region and a **Standard** board mesh.

Choose **Correlations (fast)** for the **Base design** and press **F5**. Find C at the top of the board and M at the bottom. In **Scenarios**, choose **New scenario…** and name it **Solved air**. In **Conditions > Air model**, select **Solved air (CFD)**. Keep the supplied air region.

![Use Standard solve quality and leave the grid at 1 mm near the solids and 8 mm away. The only change from base is the air model.](pop-air.png "25.2 34.3 21.2 11.4,25.2 52.5 18 12,81.4 32.1 17.5 10.4")

- **Smallest cell** sets the target spacing near the solids. Check it against the smallest gap that needs to carry air.
- **Largest cell** allows a coarser grid away from the board. Keep **Fine grid only round the board** ticked for this example.
- Leave **Turbulence** at **Laminar** for this still-air test. Keep **Solve on** at **Automatic** and check **Messages** for the device that completed the run.

Press **F5**. Check **Messages** for grid or convergence warnings. Confirm the results caption identifies the **Standard** air run.

## Check a temperature difference

Select **Solved air** in **Scenarios** and click **Compare on Board**. On **F.Cu**, drag **Swipe** across the lower and upper rows. Use the **Swipe** menu to choose **Change from design**. Does the second model cool the whole board?

![Compared with correlations, solved air predicts cooler copper at the bottom and warmer copper at the top. The star marks the largest change.](pop-solved-delta.png)

Choose **Air temperature** from the same menu for the air beside the board in **Solved air**. In 3D, use **Surroundings > Air slice** to inspect the air at a chosen height.

Under **Compare part** on **Scenarios**, check C and M in turn. Subtract M from C for each model, as in the [populated board example](../../tutorials/populated-board/index.html#compare-the-centre-column).

The predicted difference between C and M is **91.2 − 90.0 = 1.2 K** with correlations and **95.3 − 83.8 = 11.5 K** with solved air. The measured difference is **11.2 K** in the example README. Both solved junctions are still about 7 K high. A good temperature difference can hide a shared error in absolute temperature.

## Tighten the solution

The built-in air quality check runs on the **Base design**. To keep the comparison above, use **Ctrl+Shift+S** to work in a separate copy. Select **Base design**, set **Air model** to **Solved air (CFD)** and run the quality you want to check.

Use **Draft** to screen alternatives. With a current Draft result, choose **Analysis > Switch to Standard and compare**. From Standard, use **Switch to Fine and compare**. Fine reduces both target cell sizes by 20% and tightens the stopping tests. The comparison starts the air from rest.

Read **Messages** or hover over **Run** for the largest change. The percentage uses the rise above ambient in the tighter run. Compare the change in kelvin with the margin you have left. Check [board mesh sensitivity](../run/) separately so you can tell which change moved the result.
