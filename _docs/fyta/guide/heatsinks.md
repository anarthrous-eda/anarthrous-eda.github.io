A heatsink can only remove the heat that reaches its base. Before choosing a larger part, establish how much of the device’s power leaves through the case and what stands between the case and the air.

## Identify the mounting

Open a working copy of **Sandbox board (4-layer)**. Choose **Correlations (fast)** with **Standard** mesh, 25 °C still air, a horizontal board and radiation on. On **Parts**, check **Editing** shows **Base design**. Select **U1** and press **Heatsink…**.

![U1 has a 7 × 7 × 10 mm plate-fin heatsink mounted on its case. Check the mounting and interface before editing the fins.](heatsink-fit.png "1.6 12 47.8 20.4,9.7 38.1 38.9 6.2,50.2 31.5 48.8 32.6")

- **On the part’s case** connects the heatsink through the top of the package. Confirm the top θJC and check **Checklist** for a missing case model.
- **Board-mounted** represents a heatsink connected to the board through its own pads. Give that part zero dissipation. Keep the heat load on the device generating it.

Use **Turned** to align the fins with the flow. Check offsets and the footprint on **Board**. An overhang may clear neighbouring parts in plan view yet collide with a taller component.

## Specify the interface

Use the thermal resistance for the assembled joint if you have it. Alternatively enter an area resistance, or the thickness and conductivity of the interface material. For a uniform pad, divide thickness in metres by conductivity and contact area in square metres.

For example, a **0.1 mm** layer at **1 W/(m·K)** over **7 × 7 mm** gives approximately **0.0001 ÷ (1 × 0.000049) = 2.04 °C/W**. Use the area in contact with the part. Making the fins wider does not enlarge that contact patch.

## Choose rated or computed performance

Use **Browse Library** to find a rated heatsink. Check its air speed, mounting and orientation against your assembly. A rating in moving air may be far too optimistic in still air.

Use **Create** for a new geometry or **Edit** to change an existing one. With computed plate fins, tick **Ducted** only when the flow is constrained to pass between the fins. Open space around the edges lets some air bypass them.

## Measure the benefit in watts

Close the dialog with the supplied heatsink unchanged and press **F5**. Scroll right in the **Temperatures** parts table. Read **Heatsink (W)**, **T case** and the heatsink temperature on the same row.

![U1 dissipates 5 W. Just 0.614 W enters its heatsink, with the case at 181.9 °C and the heatsink at 180.5 °C.](sandbox-result.png "33.5 3 15.7 44,73.5 3 8 44,90.5 3 9.3 44")

About **12%** of U1’s power takes this route. The small temperature difference across the joint is consistent with that low heat flow. The heatsink itself is very hot, so examine its connection to the air.

## Compare a larger heatsink

1. In **Scenarios**, choose **New scenario…** and name it **25 mm heatsink**. Select U1 in **Parts** and open **Heatsink… > Edit…**. Follow the [25 mm trial](../../tutorials/heatsink-size/index.html#enlarge-the-heatsink) to increase the length and width while keeping the height, fin count and interface unchanged. Leave **Keep in the heatsink library** clear.
2. Press **F5** and set **Compare part** to **U1**. Click **Compare on Board** and drag **Swipe** across the package. Which cools more, the copper beneath U1 or the junction?
3. In **Temperatures**, use the top menu bar to switch between **Base design** and **25 mm heatsink**. The larger heatsink takes **2.45 W** and the junction falls from **191.8 °C** to **127.7 °C**. That still exceeds U1’s **85 °C** limit.

To try less power with the larger heatsink still fitted, select **25 mm heatsink** in **Scenarios** and choose **Duplicate…**. Change U1’s power on the copy. Compare the two 25 mm rows to see the effect of reducing power alone.
