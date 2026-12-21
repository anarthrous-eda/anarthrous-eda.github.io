Use the simplest model that can answer your question. When comparing two power estimates on an open board, a quick calculation of surface cooling is a useful start. When choosing which row should carry the hottest part, you also need to know what happens to the air between rows.

## Choose what to solve

Open **Conditions > Air model**. The icon beside **Run** also lets you switch models. The results caption identifies the model that produced the readings on screen. Changing the selection only affects the next run.

| Question | Start with | Check |
| --- | --- | --- |
| What if a regulator loses another 0.5 W? | **Correlations (fast)** | Keep speed and orientation fixed while varying power. |
| Does warm air from one row reach the next? | **Solved air (CFD)** | Check inlet direction, the air region and the temperature along the flow. |
| What happens in a narrow channel? | **Solved air (CFD)** | Confirm that the grid resolves the passage and the channel ends are open as intended. |

Correlations estimate heat transfer at surfaces. Solved air calculates flow and temperature on a 3D grid and exchanges heat with the solid model until the board temperatures settle. The copper, laminate and vias still belong to the board mesh.

> If you import a surrounding 3D assembly, check the warning triangle by **Run**. FYTA v1.5.0 uses correlations for that assembly even when solved air was selected.

## Set an air grid

Extract the **15 PQFPs** download and open `Populated_15PQFP.kicad_pcb` alongside its supplied `.fyta`. Save a working copy. Confirm a vertical board, still air at **13.2 °C**, fifteen parts at **3 W** each, the supplied air region and a **Standard** board mesh.

Run **Correlations (fast)** first. Record the junction temperatures of C at the top and M at the bottom. Switch to **Solved air (CFD)**.

![Use Standard solve quality, 1 mm near the solids and 8 mm away. The solver can stop before the 3000 iteration limit when the board temperatures settle.](pq-air.png "41 19.4 57 6.9,41 34.3 57 11.9,41 72.2 57 6.3")

- **Smallest cell** sets the target spacing near the solids. Check it against the smallest gap that needs to carry air.
- **Largest cell** allows a coarser grid away from the board. Keep **Fine grid only round the board** ticked for this example.
- Leave **Turbulence** at **Laminar** for this still-air test. Keep **Solve on** at **Automatic** and check **Messages** for the device that completed the run.

Press **F5**. Confirm the caption says **Solved air** and check for grid or convergence warnings. The **Air temperature** view shows the air beside the board. In 3D, use **Surroundings > Air slice** to inspect the air at a chosen height.

## Check a temperature difference

![The board is vertical. Drag across the lower row to see where the solved air model predicts stronger cooling. Both views show top copper.](pq-correlations.png "compare|pq-solved.png|Correlations|Solved air|41")

Read the junctions on **Temperatures**. The predicted difference between C and M is **91.2 − 90.0 = 1.2 K** with correlations and **95.3 − 83.8 = 11.5 K** with solved air. The measured difference is **11.2 K** in the example README. Both solved junctions are still about 7 K high. A good temperature difference can hide a shared error in absolute temperature.

## Tighten the solution

Use **Draft** to screen alternatives. With a current Draft result, choose **Analysis > Switch to Standard and compare**. From Standard, use **Switch to Fine and compare**. Fine reduces both target cell sizes by 20% and tightens the stopping tests. The comparison starts the air from rest.

Read **Messages** or hover over **Run** for the largest change. The percentage uses the rise above ambient in the tighter run. Compare the change in kelvin with the margin you have left. Check [board mesh sensitivity](../run/) separately so you can tell which change moved the result.
