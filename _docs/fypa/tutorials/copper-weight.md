The purchasing team can specify a heavier front layer. How much extra voltage will it buy? Set a simple design goal for this exercise. At **1 A** the complete path should lose no more than **12 mV**. Keep the supply at **5 V**.

## Establish the base

Open a fresh `KiCad_Sandbox.kicad_pro`. Run with **Standard** quality, a **20 °C** board and self-heating off. In **Properties**, confirm that both layers are **35 µm**. On **Nodes**, record **U2-1** and **U2-2**.

The feed loses **15.04 mV** and the return adds **2.70 mV**. If only the feed resistance halves, expect about **7.52 + 2.70 = 10.22 mV**. That would meet the goal with less than 2 mV to spare.

## Double the front copper

1. On **Board**, exit the editor. Press **W** and select **New scenario…**. Name it `Thicker feed`. FYPA opens **Properties** for the new scenario.
2. Scroll to **Stackup**. In the `F.Cu` row, type `70` in the **µm** field. Leave `B.Cu` blank so it keeps the base value.
3. Choose **Run Scenario** at the top right. The results tabs then show the scenario. Click **×** beside its name in the menu bar to check the original readings, then select `Thicker feed` again.

![Only the front layer has an override. The base thickness of B.Cu stays greyed.](thick.png "14 39 15 21")

Read the pins again. U2-1 is near **4.99248 V**, U2-2 near **0.00272 V**. The difference is **4.98976 V**. That leaves **10.24 mV** of loss, close to the prediction.

![The feed improves by about 7.52 mV. The return changes slightly in the opposite direction.](what-double.png "62 32 37 10,60 80 38 18")

The plating stays the same. The via now spans a slightly different stack, which explains the small change on GND. The entire loop improves by about **42%**.

## Test the original board at 70 °C

Create a **new** scenario called `Warm board`. Change **Board temperature** to `70` and leave **both** layer thicknesses blank. Keep self-heating off. This tests a specified copper temperature uniformly across the board.

![The board temperature changes the resistivity of the copper. Leave the 20 °C material value alone.](warm.png "33 42 15 10")

Use the default coefficient **0.00393 per °C**. From 20 to 70 °C the resistance multiplier is **1 + 0.00393 × 50 = 1.1965**. The predicted feed drop is **15.04 × 1.1965 ≈ 18.00 mV**.

![Voltage lost along the front track from the centre of the U1 pad to the centre of U2.](warm-lines.png)

## Decide what to specify

| Independent run | Feed loss | Voltage across U2 | 12 mV goal |
| --- | ---: | ---: | --- |
| 35 µm at 20 °C | 15.04 mV | 4.98226 V | Miss |
| 70 µm at 20 °C | 7.52 mV | 4.98976 V | Pass |
| 35 µm at 70 °C | 18.00 mV | 4.97877 V | Miss |

The two scenarios each start from the base. To check the purchase at **70 °C**, create one more with **both** overrides. A first estimate is **10.24 × 1.1965 ≈ 12.25 mV**.

The combined run gives **4.99100 − 0.00325 = 4.98775 V**. It misses the 12 mV goal by **0.25 mV**. The heavier front layer alone is too close to the limit. Check the minimum finished thickness and the return path before specifying the foil.
