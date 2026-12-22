Keep still air as the **base design**. Create a **scenario** to change just the airflow. FYTA keeps the two results together so you can compare the same spot on the board.

> **Which version do I need?** Use a build with **Compare on Board** on the **Scenarios** tab. FYTA v1.5.0 doesn't include Swipe. [Check the Windows releases](https://github.com/anarthrous-eda/FYTA/releases).

## Open the QFN example

1. Extract the application ZIP and open **FYTA.exe** if you haven't already.
2. Under **Design**, choose **Try an example board…** and select **QFN 10 W (KiCad)**. If a board is already open, use **File > Open Example**. You don't need KiCad.
3. Press **Ctrl+Shift+S** to save a working copy. FYTA saves changes as you make them.

![Open the example boards from the Design card on the launcher.](launcher.png "26 85 13 5")

**Used this board before?** Download the QFN ZIP above and extract it. Choose **File > Open Design** and open `ExampleDesigns/KiCad_QFN_10W/KiCad_QFN_10W.kicad_pcb`. Keep the neighbouring files together.

## Check the heat load

Open **Parts**. Check that **Editing** shows **Base design** and tick **Parts with power only**. The remaining row is **U1**, the square chip in the centre of the board. Read its **Power** and **Tj max**, the junction temperature limit.

![U1 is the only part dissipating power. Check for 10 W and a junction limit of 125 °C.](qfn-base-load.png "43.9 85 8.5 10.5,87.2 85 8.9 10.5")

Open **Checklist**. Leave the assumed material and via properties unchanged for this exercise. Check them against the fabrication details on your own board.

## Run in still air

1. In **Conditions > Surroundings**, check for **25 °C** and a horizontal board with components facing up. Leave radiation on.
2. Under **Air model**, choose **Correlations (fast)**. Under **Mesh**, use **Standard** quality. Under **Convection**, set **Mode** to **Natural (still air)**.
3. Press **Run** or **F5**. When the run finishes, open **Board** in 2D and select **F.Cu**, the top copper layer. The flame near U1 marks the hottest point on that layer, about **166.2 °C**.
4. Open **Temperatures** and compare U1's **Tj** with **Tj max**. How far over the limit is it?

![U1 reaches 173.4 °C in still air, 48.4 °C above its limit.](temperatures-still.png "36 76 24 16")

Heat passes through the package to reach the copper. That's why the junction inside U1 runs hotter than the board.

## Create a moving-air scenario

In **Scenarios**, choose **New scenario…**, name it **Moving air** and press **OK**.

![The still-air result stays in the Base design row when you create a scenario.](qfn-new-scenario.png "73.4 46.5 8.5 15")

FYTA opens the same **Conditions** tab you used for the base design.

1. Check that **Editing** shows **Moving air**. Under **Convection**, set **Mode** to **Forced (moving air)**.
2. Leave **Air given as** on **Air speed** and enter **2 m/s** in **Air speed** near the top. Keep **Flow direction** at **0°** and **The bottom face sees the same air** ticked.
3. Check **Changes from base** on the right. You should see just two changes, the convection mode and air speed.

![The top bar shows the active scenario. Check the two changes on the right.](qfn-scenario-air.png "4.2 15 18 4.7,19.8 28.5 19.5 10.2,79.3 22 14.5 21.7")

Press **Run Scenario** or **F5**. In **Scenarios**, set **Compare part** to **U1**. Read the **ΔT** and **Margin** columns for **Moving air**. Did the airflow bring U1 below its limit?

## Compare on Board with Swipe

Select the **Moving air** row and click **Compare on Board**. FYTA opens **Board** in 2D with **Swipe** selected.

![Compare on Board opens both results together. Show on Board opens the scenario alone.](qfn-compare-on-board.png "20.6 87.1 10 6.3")

Select **F.Cu**. In FYTA, drag the white handle across U1. The **base design** is on the left and **Moving air** is on the right. Both sides share one temperature scale. Double-click the handle to centre it.

![The warm area around U1 shrinks on the right. The peak on F.Cu falls from 166.2 °C to 149.6 °C.](qfn-swipe.png)

Point at the copper beside U1. The readout below the board compares both runs at that spot. At the point shown, the copper cooled from **94.6 °C** to **78.0 °C**. **ΔT** is the scenario temperature minus the base temperature, here **−16.6 K**.

Read **Base Tj** and **Scenario Tj** in the **Parts** bar. U1 falls from **173.4 °C** to **156.8 °C**. A **ΔT of −16.5 K** means it runs about 16.5 °C cooler. A **margin of −31.8 K** means it's still 31.8 °C too hot. FYTA calculates the change before rounding.

Open the **Swipe** menu at the top left of the canvas. Choose **Change from design** to map **ΔT** across the layer. Where did the board cool most?

![The star marks the largest change on F.Cu. Blue shows cooling and red shows warming on the default scale.](qfn-swipe-delta.png)

Use the same menu to see **Temperature** or **Heat flow** for **Moving air** alone. The name in the top menu bar tells you which scenario is active.

## Try 7 W in a second scenario

1. Return to **Scenarios**, select **Moving air** and choose **Duplicate…**. Name the copy **Moving air, 7 W**.
2. In **Parts**, check that **Editing** shows the copy. Set U1's **Power (W)** to **7**. The copy keeps the 2 m/s airflow.

![Only the copy uses 7 W. Check the power cell and Changes from base.](qfn-scenario-power.png "4.2 27.2 18 8.6,43.8 75.5 8.8 9.5,79.5 80 14.5 15")

Predict whether U1 will now be below 125 °C. Press **Run Scenario** and compare the three rows for **U1**.

![At 7 W the junction reaches 117.7 °C. The margin turns positive at +7.3 K.](qfn-scenario-results.png "63.7 72.7 35.3 20.5")

**Why does FYTA still show Warn?** U1 uses about **93%** of its thermal budget, above the 85% warning threshold.

FYTA always compares a scenario with the base design. The **−55.7 K** change includes both airflow and reduced power. Compare the two moving-air rows to see the effect of power alone. Reducing U1 from 10 W to 7 W cooled it by a further **39.1 °C**.

Choose **Compare on Board** again. Use the top menu bar to switch between the two scenarios without leaving **Board**. Select **Base design** there to return to still air at 10 W.

For another way to remove heat, try [comparing a copper pour with thermal vias](../copper-or-vias/).
