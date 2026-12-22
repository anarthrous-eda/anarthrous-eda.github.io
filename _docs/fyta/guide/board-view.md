The **Board** tab answers two different questions. Before the run you can inspect where the copper connects. After the run you can follow the temperature across that same geometry. For this example use the [QFN still-air setup](../set-up-a-board/).

## Isolate the layer

1. In **Physical layers**, click **F.Cu** to make the top layer active. Shift-click its eye to show just that layer. Repeat to bring the others back.
2. In **Board Features**, turn on **Vias** and **Pads**. Locate the group of holes beneath the centre of U1. Toggle the copper outline if the lines hide the surface colour.
3. Press **F5**. In the menu beside **Edit**, choose **Temperature**. Press **M** to cycle through the available fields or **Shift+M** to go backwards.

![The selected F.Cu row shows the layer peak. The menu on the right selects the field. Use Board Features to reveal vias or hide outlines.](board-layers.png "1.5 14 57.2 7.4,75.3 1.4 24 10.8,1.7 74 23.8 6.2")

The eye controls visibility. Selecting a row makes it active and also reveals it if hidden. Hiding an outside copper layer hides the parts on that face. Expand **3D models > Part bodies** to inspect the available models, including in **Copper** view. If a part disappears when you switch layers, check the eye before looking for an import problem.

## Follow the heat through the board

On **Temperatures > Layers**, read **T max**, **T mean** and the hot spot coordinates. The hottest point on F.Cu is near **(99.92, −96.34) mm**. The maximum on B.Cu is close to the centre of U1 at **(100, −100) mm**.

![The peak falls by almost 30 °C from front to back. The layer means are both about 60.6 °C.](layer-temperatures.png "9.2 17.4 27.4 28.6,9.2 79.5 27.4 16.7,36.5 17.4 37.8 28.6")

This figure compares two layers of one run. Drag across the package to match positions on opposite faces. FYTA’s **Swipe** compares two runs on the same layer. The plots use a common scale. The dashed outline projects U1 onto each layer.

![Front and back layer temperatures around U1 in still air. The same 60 × 48 mm area is shown from above in both views.](qfn-front.png "compare|qfn-back.png|F.Cu|B.Cu|48")

The **166.2 °C** front peak and **136.4 °C** back peak describe different positions. To estimate the local drop through the board, hover at the **same X and Y** on both layers. For a direct visual comparison, drag the colour scale handles or double-click a handle to enter a limit within the available range.

## Identify the marker

| Marker | What to read |
| --- | --- |
| Flame | The hottest point on the displayed layer in 2D. In 3D it follows the hottest point across the visible layers. |
| Star | Largest change in a scenario comparison or highest convection coefficient in that view. |
| Red triangle | Heat load. Hover over the part to check its power. |
| Blue triangle | Heatsink. After the run, hover to see the heat it takes. |

## Check the part behind the colour

Select U1 in the **Parts** bar. The board beneath U1 is **163.8 °C**. The junction is hotter still. The bar reports the margin as a temperature difference in kelvin.

![U1’s board and junction readings differ by 9.6 °C. A margin of −48.4 K means the junction exceeds its limit.](board-margin.png "15 13 35.6 75,78.2 14 17.7 72")

Use [the junction and budget columns](../temperatures/) to assess the component. **Temperatures** follows the design or scenario selected in the top menu bar.

## Compare runs with Swipe

1. Create or reopen the [Moving air scenario](../../tutorials/first-simulation/index.html#create-a-moving-air-scenario). Select it on **Scenarios** and press **Run Scenario** if it needs a result.
2. Click **Compare on Board**. FYTA opens **Swipe** in 2D. Select **F.Cu**. The label below the canvas controls names both runs.
3. Drag the white handle across U1. The **base design** stays on the left and the **scenario** on the right. Pan and zoom either side to move both views together.

![Use the top menu bar to change scenarios while staying on Board. The layer list compares the two peaks on each layer.](qfn-active-design.png "78.1 0.5 12.3 2.6,57.9 3.2 13.3 8.1,10.6 17.2 8.6 10.3")

Point at the copper to read both temperatures at the **same position**. Here **78.0 − 94.6 = −16.6 K**. The peaks in **Physical layers** can occur at different positions. For junctions, use **Base Tj** and **Scenario Tj** in the **Parts** bar.

Double-click the handle to centre it. With the handle focused, use **Left** or **Right** for a 1% step, or hold **Shift** for 10%. **Home** reveals the entire scenario and **End** reveals the entire base. Neither changes the active scenario.

## Choose the field to inspect

Open the **Swipe** menu at the top left of the canvas. Choose **Change from design** to map the scenario temperature minus the base temperature. On the default scale, blue means cooling and red means warming. The star marks the largest change on the active layer.

![The menu selects the field. Heat flow and Temperature show Moving air alone. Swipe brings back the divider.](qfn-board-modes.png "30.3 15.5 12.3 10.8,56.9 16.2 12.1 2.9")

Choose **Temperature**, **Heat flow** or **Air temperature** for the active result. Switching to 3D leaves Swipe. To view a different result, use the top menu bar. Choose **Base design** there or press **×** beside the scenario name to return to still air.
