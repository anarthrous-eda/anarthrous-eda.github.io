Use **Fixes** to identify a possible improvement and **Scenarios** to test a specific change. Keep the same current, voltage and mesh for both runs so that you can attribute the difference to the proposed change.

## Choose the next experiment

Solve the KiCad Sandbox at **1 A**. Open **Fixes** and select **Run fixes report**. You can also right-click a sink row in **Nodes** and choose **Show fixes for…**. Select U2. **Go** locates the proposed change on the board.

![At 1 A the estimated gain from widening the feed is larger than the gain from a single extra return via.](fix-base.png "12 19 88 18,12 38 88 35")

The estimate for widening the feed by **0.25 mm** is around **4.4 mV**. Adding a ground via beside an existing one is estimated at about **0.44 mV**. These are sensitivity estimates. A proposed change to track width needs a revised PCB and a fresh solve. A thickness trial is possible directly in FYPA.

## Create a scenario

Return to **Board**. Leave editor mode, press **W** to open the **Scenarios** panel and choose **New scenario…**. Name it `Thicker feed`. FYPA opens **Properties** with the new scenario selected beside **Editing**. Under **Stackup**, set **F.Cu** to **70 µm**. Leave the other fields blank. Choose **Run Scenario** at the top right, or press **F5**.

![New scenario… starts another scenario from the base. Solved marks a completed run.](new.png "81 3 18 21,1 46 97 24")

A new scenario inherits the base, even if another scenario is selected. To copy a scenario, use **More > Duplicate…**. To combine a hot enclosure with heavier copper, enter both changes in a single scenario. To change the supply voltage or load current, return to the base setup and solve again.

## Read the right result

| Show | Board | Nodes and Vias |
| --- | --- | --- |
| Base | Original fields | Original readings |
| Scenario | Scenario fields | Scenario readings |
| Swipe | Base on the left, scenario on the right | Scenario readings |
| Change | Scenario minus base | Scenario readings |

The buttons are in the **Scenarios** panel on **Board**. FYPA selects **Scenario** after the run, and every results tab then follows the scenario. **Swipe** divides the 2D board with a movable line. In **Change**, blue marks improvement and red marks deterioration for the selected measure. A white region has little or no change. The menu bar names the active scenario. Click **×** there to return to the base. The **Scenarios** tab compares every run in one table.

![The top row of buttons selects the view. The summary and node changes use their own column units.](what-double.png "7 12 43 10,1 23 98 38,1 71 98 26")

For U2, the feed saves about **7.52 mV**. The return changes by only about **0.02 mV**. Switch to **Nodes** with the scenario active to check the new pin difference of **4.98976 V**. Clear **Changed only** if a reference point disappears from the comparison.

## Try a via or a cooling change

For a via study, select a scenario and choose **Punch vias**. Work on the 2D base view. Check the selected via type, net, pitch and clearance before placing one via or dragging out an array. Solve again and inspect current sharing on **Vias** with the scenario active. Confirm manufacturability in the PCB design before adopting a proposal.

For a temperature study, turn on the coupled solve and keep heat spreading consistent between cases.

![The same bottom copper at 2 A with two assumed cooling coefficients. Compare the temperature rise at a fixed point.](rise-20.png "compare|rise-60.png|20 W/(m²·K)|60 W/(m²·K)|46")

Re-run any scenario marked out of date after changes to the base. Generating a report returns the viewer to **Base**. Keep the trial settings and measured changes with your review notes.
