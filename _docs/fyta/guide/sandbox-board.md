Use a sandbox to test a layout decision before routing. For instance, can a regulator reach an internal plane through the laminate alone, or should you reserve space for thermal vias? The four-layer example lets you try both arrangements.

## Start from the outline

Extract the download and open `ExampleDesigns/Sandbox_Board/Sandbox_Board.fyta`. Press **Ctrl+Shift+S** to work in a copy. Choose **Base design** in the top menu bar and open **File > Edit Sandbox Board** to inspect it. For a new design, **File > New Sandbox Board** opens the same controls.

![The example is 100 × 80 mm with a 3 mm corner radius. The four 3.2 mm holes sit 4 mm in from the adjacent edges.](sandbox-outline.png "12.8 13.2 32.3 9.6,2.3 46.4 95.2 25")

1. In **Board**, choose a rectangle, rounded corners or a polygon. For a polygon, enter one pair of X and Y coordinates per corner in perimeter order.
2. Enter the board size in millimetres. Use **Add Hole** to locate each mounting hole by centre and diameter.
3. Compare the diagonal pair of holes at **(4, 4)** and **(96, 76)** with the example. Their centres are 92 mm apart in X and 72 mm apart in Y. That check catches a common mistake with edge offsets.

## Choose how much copper to include

Open the dialog’s **Stackup** tab. Read each row as a copper foil followed by the insulating gap **below** it. The example has two 35 µm outer foils and two 17.5 µm inner foils.

![Only the two inner layers are solid. The grey 30% values have no effect until you select Partial.](sandbox-fill.png "59 40.5 19.7 54,79 40.5 18.5 20")

| Copper fill | What FYTA represents | When to use it |
| --- | --- | --- |
| Bare | No continuous background copper | A face where you will draw local copper explicitly |
| Partial | A layer with conductivity scaled by its coverage | An early estimate for a routed signal layer |
| Solid | Copper across the board | An uninterrupted plane or an optimistic bound on a pour |

Under **Copper**, check the margin around each placed part. The supplied **1 mm** adds local copper even on a bare face. On a partial layer the coverage also scales the conductivity of the local pours. A 30% layer cannot tell you where a narrow track will interrupt a heat path.

## Place a heat load

On a new board, enter editor mode with **E** if needed. Press **P** to draw the part’s footprint on the intended face. Set its designator, package and power. Press **C** to draw a copper rectangle on the displayed layer. Check the face again after switching layers.

To follow the example, inspect the existing U2 near **(72, 58) mm**. It is a **5 × 5 mm** regulator dissipating **1.2 W**. Leave the other two parts and U1’s heatsink in place. Adding a second U2 would count the load twice.

## Bound a layout decision

Finish editing the base board. Choose **Correlations (fast)** and a **Standard** mesh. Run in still air at **25 °C**, board horizontal and radiation on. U2 reaches about **105.6 °C**.

In **Scenarios**, set **Compare part** to **U2**. Select **Top layer poured** and press **Run Scenario**. Its **84.9 °C** junction gives you a target for a very generous pour. Click **Compare on Board**. Drag the **Swipe** handle across **Top** from U2 towards U1. Where else would the extra copper help?

Try [the saved local via array](../scenarios/index.html#read-a-saved-scenario) before reserving the entire top face. Once the layout exists, repeat the check with its actual pad shapes, cut-outs and copper connections.
