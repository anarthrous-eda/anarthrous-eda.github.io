On the KiCad Sandbox the ground path loses about **2.70 mV** at **1 A**. A colleague suggests making the plane thicker. Before changing the stackup, find out how much of that loss actually occurs in the plane.

## Trace the return

Extract the ZIP. Open `KiCad_Sandbox.kicad_pro` in **FYPA** and press **F5**. Keep the **1 A** load, **Standard** quality and **20 °C** board temperature. In **Properties**, check for **0.025 mm** through plating.

On **Board**, show `GND` on `B.Cu`. The current leaves U2 on the front, goes down to the back at **X = 120 mm**, crosses the plane and comes back up to U1 at **X = 100 mm**. Each barrel carries the full current.

![The two through vias are on GND at different X positions. Clear the warning filter to see both.](via-sort.png "22 5 35 19,48 28 15 65")

## Read the two ends of a via

In **Vias**, leave **Show only warnings** off. Sort by **X (mm)** and scroll across to **V top** and **V bottom**. Use the X coordinate to identify the via if the order is reversed.

![Each barrel carries about 1 A. The signed voltage changes have opposite signs because the current changes direction.](barrels.png "0 7 35 86,35 7 33 86")

| Via | Front potential | Back potential | Loss along current |
| --- | ---: | ---: | ---: |
| By U2 | 2.699 mV | 1.818 mV | 0.881 mV |
| By U1 | 0.000 mV | 0.881 mV | 0.881 mV |

Keep the **units in the column headings** in view. The two potentials are in volts. The difference is already in millivolts. To find the heating in one barrel, multiply the magnitude of its drop by its current. **0.881 mV × 1 A = 0.881 mW**.

## Split the budget

The difference between the **bottom** readings is **1.818 − 0.881 = 0.937 mV**. Add the two barrel losses to get about **2.70 mV** from U2 back to U1. Small differences in the last digit come from rounding.

The barrels account for about **65%** of the return loss. Even a perfectly conducting plane would still leave both barrels in the circuit.

## Try a thinner via wall

1. Return to **Board**, leave **Edit** and press **W**. Choose **New scenario…** and name it `Thin plating`. FYPA opens **Properties** for the new scenario.
2. Under **Via plating: through / PTH**, enter `0.015`. This is **15 µm**. Leave the copper layers unchanged and choose **Run Scenario**.
3. Read **Vias** again. The tab now shows the scenario. Each barrel now loses about **1.43 mV**. Check **Nodes** for a return rise of **3.80 mV** at U2.

![The through plating field takes millimetres. The other via types retain their base values.](plate.png "33 65 15 13")

![The thinner barrels raise both ends of the bottom plane relative to U1. The potential difference across the plane hardly changes.](wall-25.png "compare|wall-15.png|25 µm|15 µm|52")

The plane still loses about **0.94 mV**. Its colour changed because the via beside U1 now raises the whole plane further above the reference. Compare the endpoints before attributing the change to the copper sheet.
