When a result surprises you, keep the current setup with **File > Save a Copy**. Record the part, layer, power and results caption. Change one input at a time so you can tell which correction made the difference.

## Run is grey

When the selected design or scenario is up to date, the top **Run** or **Run Scenario** button turns grey and **F5** is disabled. Reopening a design can restore the last run for that variant. Hover over **Run** to check it. Hold **Ctrl** and click **Run** to solve again with unchanged inputs.

After a base design edit the previous solution can stay visible. An amber **out of date** caption means those numbers belong to the earlier setup. The icon beside **Run** describes the next air model. The results caption names the previous one. Press **F5** and wait for the new result.

![After a change, the results caption turns amber and Run becomes available. A narrow tab strip can shorten the warning.](out-of-date.png "40.2 7 16.3 82.5,89.5 26 10.1 63")

## My scenario shows copper or has no Swipe

1. Check the name in the top menu bar. The same choice applies to **Board**, **Temperatures** and the setup tabs. If the scenario says **Not run**, **Board** shows copper and **Temperatures** has no results. Press **F5** or select its row in **Scenarios** and click **Run Scenario**.
2. If you edited the base or reopened the project, run the scenario again if needed. FYTA updates a missing or outdated base as part of the comparison.
3. With a finished scenario selected, click **Compare on Board**. Both runs need matching layers in the same order. Different mesh sizes are fine. **Show on Board** displays one result. Choose **Swipe** from the canvas menu for the divider.
4. If you switched to 3D, choose **Swipe** again for 2D. If the divider is at the edge, double-click its handle to centre it.

If your **Scenarios** tab has no **Compare on Board** button, check the build. FYTA v1.5.0 predates Swipe. See [Compare scenarios](../scenarios/).

## An import, edit or report command is grey

Choose **Base design** in the top menu bar to enable board editing, imports, **Auto Setup** and report generation. Use **Parts**, **Stackup** and **Conditions** for changes to an individual scenario.

## Parts are missing or show no power

On **Parts**, clear **Parts with power only** and **ICs only**, then use **Clear column filters** if available. Check the count beside **Export table**.

![This filter shows one of nine QFN parts. Clear it to find the eight unpowered capacitors.](qfn-base-load.png "20.3 44.8 11.6 8.4,85.1 65.4 7.7 8.6")

If the count is still low, check the fitted variant. For plain Gerbers, use **File > Import > Pick-and-Place** and verify the units, side and position against the copper. For imported losses, check unmatched designators and the threshold for transferring small loads into **Spread power**.

## The result looks too hot

| Symptom | Check first | Quick test |
| --- | --- | --- |
| Whole board too hot | Total dissipation and input units | For half a watt type `500mW`. Typing `500` means 500 W. |
| Regulator far too hot | Output rail and **Simple** | The [sandbox rail example](../heat-loads/) should give 1.2 W. A 10.8 W result adds the output. |
| Copper plausible, one junction very hot | Package, exposed pad and contact | Read **Model**, compare **Tj** with **T board** and check [which θJC value applies](../package-models/). |
| A whole row looks wrong | Flow direction and air heating | Compare the inlet and downstream rows with [solved air](../air-models/). |
| Heatsink hardly helps | Mounting and interface | Check **Heatsink (W)** before changing the fin count. |

If the map appears uniformly hot or cold, check the scale endpoints and the active layer. Check the active design in the top menu bar. In **Swipe**, compare the pointer with the same copper location and the **Parts** bar with the junction on **Temperatures**.

## My results differ from a tutorial

Extract a clean copy from the tutorial ZIP. Keep its neighbouring files together and open the specified board. Check the FYTA version, orientation, ambient, radiation, power, air model and mesh. The sandbox exercises explicitly select **Correlations (fast)**.

As a control, [run the QFN example](../set-up-a-board/) in still air. **166.2 °C** on F.Cu, **163.8 °C** under U1 and **173.4 °C** at its junction are three compatible results from one run. Check the quantity before changing a setting to make two values agree.

## A calculation did not settle

1. Read the final entries in **Messages** and the solver details under **Temperatures > Model**. An iteration limit means the requested stopping test may still be unmet.
2. If a solved air grid missed the board, reduce **Smallest cell** or use **Fine** solve quality. Confirm that the warning clears. Changing only the board mesh leaves the air grid setting alone.
3. If the board is captured and temperatures are still settling, increase the air iteration limit and rerun. Check the trend and compare the final readings at a tighter quality.
4. If the result changes by an amount comparable to your margin, record the range and investigate before treating the part as passing.
