A scenario keeps the current design as the reference and changes only the inputs you specify. Use one per proposed modification. That way a cooler regulator in the second run cannot be mistaken for a benefit carried over from the first.

## Establish the reference

Open a fresh **Sandbox board (4-layer)**. Keep the original 7 mm heatsink, **5 W** at U1, **1.2 W** at U2 and **1 W** at Q1. Use **Correlations (fast)**, **Standard** mesh, 25 °C still air, horizontal with radiation on. Press **F5** and record U2’s junction on **Temperatures**. Expect about **105.6 °C**.

## Read a saved scenario

Open **Scenarios**, select **Vias under U2** and scroll to **Thermal vias**. The saved array has **4 rows**, **4 columns**, **1 mm** pitch and a **0.3 mm** drill. Check the entry in the list below the controls. The controls above it prepare another array.

![The saved array is already in the list. Press Run Scenario once and read U2 in the bottom table. Pressing Add would create another array.](via-scenario.png "1.4 9.4 23.2 3.9,26.8 33 22.6 4.5,26 59.3 7.1 5.6,26 82.1 39.6 5.7")

Press **Run Scenario**. FYTA also solves the reference if it needs updating. Check **As designed** against your recorded junction. The **Change** column subtracts the reference from the scenario. A negative change means cooling.

## Inspect the effect on the board

Press **Show on Board** and select **Change from design**. The star marks the largest change in board temperature. Use **Showing** to return to the design. **Temperatures** continues to show the original design while you view a scenario on **Board**.

![Top layer around U2 before and after adding the vias. The dashed square marks the 5 mm package. These maps show absolute temperatures on the same 40–100 °C scale.](u2-before.png "compare|u2-vias.png|As designed|16 vias|48")

At U2, **Via share** rises to about **61%**. This is the net heat travelling down vias in the footprint as a fraction of the part’s power. Nearby heat can also cross that footprint. Use the junction change to judge the benefit.

## Compare alternatives

Run **Top layer poured**. This starts again from the same reference. Record each part by designator because the order can change between runs.

| Part | As designed | Vias under U2 | Top layer poured |
| --- | ---: | ---: | ---: |
| U1 | 191.8 °C | 191.8 °C | 136.2 °C |
| U2 | 105.6 °C | 92.3 °C | 84.9 °C |
| Q1 | 104.3 °C | 104.3 °C | 92.7 °C |

The vias help U2 locally. The pour benefits all three parts, yet U1 remains over **85 °C**. The two reductions at U2 cannot simply be added together.

## Test a combined change

Select **Vias under U2**, press **Duplicate**, then use **Rename** to name the copy `U2 vias with top pour`. Under **Copper**, tick **Top**. Check the saved array is still listed and leave the other layers and conditions unchanged. Run the copy.

Compare its U2 junction with **84.9 °C** to find the extra benefit of adding vias once the pour exists. The combined result is **81.5 °C**. The vias now reduce the temperature by another **3.4 °C**, compared with **13.3 °C** on the original board. Their share falls to about **35%** because the pour gives heat another route out of the footprint.

Keep the original scenarios for the [review report](../reports/). The saved arrangements are thermal experiments. Any proposed via pattern still needs to fit the pads, nets and routing rules in the layout.
