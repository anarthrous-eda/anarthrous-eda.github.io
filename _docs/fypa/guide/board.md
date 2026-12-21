Use the board map to find where a change occurs. Use the pin and via tables to put numbers against the physical connections. Start with one rail and one layer, then add context as you need it.

## Separate solved copper from the layout

Open the solved KiCad Sandbox. On **Board**, show **F.Cu** and `+5V`. Use the first eye in **Physical layers** to control the solved layer. The second eye shows the rest of that layer's copper for context. A piece of visible copper may have no electrical result.

![The physical layers and rails have separate controls. The return is hidden in this view.](rails.png "5 13 21 23,5 56 43 16")

On a dense board, turn on **Components**, **Pads**, **Designators** or **Vias** under **Board Features**. Press **O** for copper outlines. With the pointer over the board, switch between 2D and 3D using **2** and **3**. Use 2D for lining up pads on different layers.

![Components and designators help identify the part. The via overlay shows where current can change layers.](features.png "4 15 58 10,4 47 58 18")

## Pick the field for the question

Click the field selector or press **M** to cycle forward and **Shift+M** to go back.

| Field | Read it when you need to know |
| --- | --- |
| Voltage, V | Potential at a point relative to the solution reference |
| Voltage Drop, V | Change along a rail relative to its supply |
| Current Density, A/mm² | Where current is forced through a small cross-section |
| Power Density, W/mm² | Where resistive heating is concentrated over an area |
| Via Current, A | Which vertical connections carry the load |
| Temperature | Where the copper warms in a coupled run |

Use **A** for current-flow arrows on the heatmap and **V** for the via overlay. If a temperature field is unavailable, check whether the result contains a coupled solve.

## Read the scale before the colours

On the example feed, **Voltage** spans only about **4.985 to 5 V**. A large colour change therefore represents about **15 mV**. Hover to follow a value on the scale. **Shift-drag** on the scale to pin a reading and right-click to release it. Press **T** if the probe tooltip is hidden.

![Look at the unit, the two end readings and the Results control below the map.](scale.png "5 4 80 51,2 83 19 16")

A clipped range can hide the true peak. For a before-and-after check, use the same field, layer, viewpoint and limits. Here the bottom return plane is shown at two currents on a common scale.

![The two vias stay in place. The potential rises throughout the plane as the current increases.](ground-one.png "compare|ground-two.png|1 A|2 A|48")

## Carry a selection into the tables

Use the gold **Global Focus** control to restrict the other tabs to a rail, or right-click the rail in the list. Clear it when you need both rails of a two-net loop. A local visibility change on Board can otherwise be confused with a filter on every tab.

Expand **Results** or click a marker to locate the associated pin. Switch to **Nodes** to read its voltage at full table precision and identify the pad you would probe on the bench.
