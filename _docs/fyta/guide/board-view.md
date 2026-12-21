The **Board** tab answers two different questions. Before the run you can inspect where the copper connects. After the run you can follow the temperature across that same geometry. For this example use the [QFN still-air setup](../set-up-a-board/).

## Isolate the layer

1. In **Physical layers**, click **F.Cu** to make the top layer active. Shift-click its eye to show just that layer. Repeat to bring the others back.
2. In **Board Features**, turn on **Vias** and **Pads**. Locate the group of holes beneath the centre of U1. Toggle the copper outline if the lines hide the surface colour.
3. Press **F5**. In the menu beside **Edit**, choose **Temperature**. Press **M** to cycle through the available fields or **Shift+M** to go backwards.

![The selected F.Cu row shows the layer peak. The menu on the right selects the field. Use Board Features to reveal vias or hide outlines.](board-layers.png "1.5 14 57.2 7.4,75.3 1.4 24 10.8,1.7 74 23.8 6.2")

The eye controls visibility. Selecting a row makes it active and also reveals it if hidden. Hiding an outside copper layer hides the parts on that face. If a part disappears when you switch layers, check the eye before looking for an import problem.

## Follow the heat through the board

On **Temperatures > Layers**, read **T max**, **T mean** and the hot spot coordinates. The hottest point on F.Cu is near **(99.92, −96.34) mm**. The maximum on B.Cu is close to the centre of U1 at **(100, −100) mm**.

![The peak falls by almost 30 °C from front to back. The layer means are both about 60.6 °C.](layer-temperatures.png "9.2 17.4 27.4 28.6,9.2 79.5 27.4 16.7,36.5 17.4 37.8 28.6")

Drag across the package to compare the two layers at the same board coordinates. The plots use a common scale. The dashed outline projects U1 onto each layer.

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

Use [the junction and budget columns](../temperatures/) to assess the component. If **Showing** names a scenario, return to the design before comparing the board with the **Temperatures** tab.
