Keep one **base design** and give each proposed change a name. Use **Scenarios** to compare the same part across all runs. Use **Swipe** on **Board** to find where a change heats or cools the copper.

> Use a build with **Compare on Board** on the **Scenarios** tab. FYTA v1.5.0 predates Swipe. [Check the Windows releases](https://github.com/anarthrous-eda/FYTA/releases).

## Choose what you are editing

The selector in the top menu bar appears once the design has scenarios. Choose a name to switch **Parts**, **Stackup**, **Conditions**, **Board** and **Temperatures** together. You stay on the current tab. Select **Base design** or click **×** beside the name to return to the original setup.

- **New scenario…** starts from the base design, even when another scenario is active. Give it a name and press **OK**. From **Scenarios**, FYTA opens **Conditions**.
- **Duplicate…** copies the selected scenario’s changes. Give the copy a name. Use it when you want to keep one change and add another.
- To try a saved scenario, select its row. You can run it without editing anything.

## Use the normal setup tabs

Check **Editing** before changing a value. Enter power on **Parts**, layer thickness on **Stackup** or airflow on **Conditions**, just as you would for the base design. A scenario inherits the settings you leave alone.

![In the first simulation, Moving air changes only convection mode and speed. Both changes appear on the right.](qfn-scenario-air.png "4.2 15 18 4.7,19.8 28.5 19.5 10.2,79.3 22 14.5 21.7")

If the list is hidden, click the change count to show **Changes from base**. Click an entry to go to its control. Use **↺** beside an entry to inherit that setting again. **Reset all** removes every change from the selected scenario. To see the original result without losing your trial, switch to **Base design**.

Press **Run Scenario** or **F5**. FYTA also solves the base if needed. Editing one scenario clears its result. Editing the base can affect every scenario, so rerun the comparisons you need. The [first simulation](../../tutorials/first-simulation/index.html#create-a-moving-air-scenario) walks through a new scenario and a duplicate.

## Read a saved scenario

1. Open a working copy of **Sandbox board (4-layer)**. Select **Base design**. Keep the 7 mm heatsink, **5 W** at U1, **1.2 W** at U2 and **1 W** at Q1. Use **Correlations (fast)**, **Standard** mesh, 25 °C still air, horizontal with radiation on. Press **F5**.
2. In **Scenarios**, set **Compare part** to **U2**. Select **Vias under U2** and click **Copper and vias…**. The list already contains sixteen vias in a 4 × 4 array at 1 mm pitch with 0.3 mm drills. The fields above the list prepare another array. Click **Done**.
3. Press **Run Scenario**. In the upper table, U2 falls from **105.6 °C** to **92.3 °C**. **ΔT** is scenario minus base, here **−13.3 K**. The lower table compares every part for the selected trial. Find U2 there and check **Via share**.

**Via share** divides the net heat travelling down the vias inside U2’s footprint by U2’s power. Here it reaches about **61%**. Nearby heat can also cross the footprint, so use the junction change to judge the benefit.

Check the label beside the temperature. **Tj** is the junction reading. If FYTA has only a board temperature, it shows **Board** instead. When one row has a junction temperature and the other only a board temperature, FYTA leaves **ΔT** blank.

## Inspect the effect on the board

Click **Compare on Board**. In **Swipe**, select **Top** and zoom in on U2. Drag the white handle across the pad. Both sides use the same scale. The left shows the base design and the right shows the sixteen vias.

![At the pointer the copper cools by 13.0 K. Select U2 in the Parts bar to see the 13.3 K junction reduction.](sandbox-vias-local.png)

Choose **Change from design** in the **Swipe** menu to find the largest local change. Select **Temperature** or **Heat flow** to inspect the active scenario alone. **Show on Board** also opens the selected result on its own. See [Board controls and shortcuts](../board-view/index.html#compare-runs-with-swipe).

## Compare alternatives

Return to **Scenarios**, select **Top layer poured** and press **Run Scenario**. Change **Compare part** to inspect each device. Both rows use the same base design.

| Part | Base design | Vias under U2 | Top layer poured |
| --- | ---: | ---: | ---: |
| U1 | 191.8 °C | 191.8 °C | 136.2 °C |
| U2 | 105.6 °C | 92.3 °C | 84.9 °C |
| Q1 | 104.3 °C | 104.3 °C | 92.7 °C |

The vias help U2 locally. The pour benefits all three parts, yet U1 remains over **85 °C**. Would fitting both give U2 the sum of the two reductions?

## Test a combined change

1. Select **Vias under U2**, click **Duplicate…** and name the copy **U2 vias with top pour**.
2. Return to **Scenarios**. With the copy selected, open **Copper and vias…**. Tick **Top** and check that the original array is still in the list. Click **Done**.

![Only Top is filled. The list already contains the U2 array. Pressing Add would create another array.](sandbox-geometry.png "2 12 9.5 8.5,2.3 44.5 29 7.4")

Press **Run Scenario** with **Compare part** set to **U2**. Each **ΔT** still uses the base. To isolate the benefit of adding vias to a pour, compare the two rows that already have the pour.

![The top table compares U2 across four runs. The lower table shows all three parts for the combined trial. Check Via share in the U2 row.](sandbox-all-window.png "55.1 30.8 11.8 5.6,55.1 42.5 11.8 5.6,34.9 93.2 6.3 4.5")

The vias now reduce the junction by another **3.4 °C**, compared with **13.3 °C** on the original board. Their share falls to about **35%** because the pour gives heat another route out of the footprint.

Keep the scenarios for the [review report](../reports/). Check the proposed via pattern against the pads, nets and routing rules in the layout.
