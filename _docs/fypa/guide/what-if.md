Use **Fixes** to identify a possible improvement and **What-If** to test a specific change. Keep the same current, voltage and mesh for both runs so that you can attribute the difference to the proposed change.

## Choose the next experiment

Solve the KiCad Sandbox at **1 A**. Open **Fixes** and select **Run fixes report**. You can also right-click a sink row in **Nodes** and choose **Show fixes for…**. Select U2. **Go** locates the proposed change on the board.

![At 1 A the estimated gain from widening the feed is larger than the gain from a single extra return via.](fix-base.png "12 19 88 18,12 38 88 35")

The estimate for widening the feed by **0.25 mm** is around **4.4 mV**. Adding a ground via beside an existing one is estimated at about **0.44 mV**. These are sensitivity estimates. A proposed change to track width needs a revised PCB and a fresh solve. A thickness trial is possible directly in FYPA.

## Create a controlled trial

Return to **Board**. Leave editor mode, press **W** and choose **New…**. Name the trial `Thicker feed`. Under **Stackup**, set **F.Cu** to **70 µm**. Leave the other fields blank. Choose **Save and Run**.

![The New button starts another trial from the current base. A tick identifies a completed run.](new.png "84 6 15 25,1 34 28 19")

A new trial inherits the base, even if you were looking at another trial. To combine a hot enclosure with heavier copper, enter both changes in a single scenario. To change the supply voltage or load current, return to the base setup and solve again.

## Read the right result

| Show | Board | Nodes and Vias |
| --- | --- | --- |
| Base | Original fields | Original readings |
| What-if | Trial fields | Trial readings |
| Difference | Trial minus base | Base readings |

The panel normally opens **Difference** after the solve. Blue marks improvement and red marks deterioration for the selected measure. A white region has little or no change. For absolute readings, explicitly choose **What-if**. The menu-bar indicator tells you which result is active.

![The top row of buttons selects the view. The summary and node changes use their own column units.](what-double.png "7 9 34 8,1 18 97 21,1 48 97 16")

For U2, the feed saves about **7.52 mV**. The return changes by only about **0.02 mV**. Switch to **Nodes** in the trial view to check the new pin difference of **4.98976 V**. Clear **Changed only** if a reference point disappears from the comparison.

## Try a via or a cooling change

For a via study, select a scenario and choose **Punch vias**. Work on the 2D base view. Check the selected via type, net, pitch and clearance before placing one via or dragging out an array. Solve again and inspect current sharing on **Vias** in the What-If view. Confirm manufacturability in the PCB design before adopting a proposal.

For a temperature study, turn on the coupled solve and keep heat spreading consistent between cases.

![The same bottom copper at 2 A with two assumed cooling coefficients. Compare the temperature rise at a fixed point.](rise-20.png "compare|rise-60.png|20 W/(m²·K)|60 W/(m²·K)|46")

Re-run any scenario marked out of date after changes to the base. Generating a report returns the viewer to **Base**. Keep the trial settings and measured changes with your review notes.
