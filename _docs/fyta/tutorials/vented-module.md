Eight vertical boards stand **6.35 mm** apart in an enclosure open at the top and bottom. As the resistors warm the air, it rises through the gaps and draws fresh air in below. You’ll use one middle board to study the channel, then check the predictions against measurements of the complete module.

## Check the channel

1. Choose **File > Open Example > Validation: vented multi-board module**. For the download, extract the ZIP and open `Vented_Module.kicad_pcb` in **ExampleDesigns > Validation_Vented_Module**. Leave the matching `.fyta` beside it. Save a working copy with **Ctrl+Shift+S**.
2. With **Base design** selected, check **Parts** for **40 resistors** at **0.33 W** each. Expect **13.2 W** on this board. Multiplying that load by eight would put the entire module’s power on one board.
3. Check **Conditions** for a vertical board in still air at **24 °C**. Under **Air model**, use **Solved air (CFD)**, **Standard** solve quality, **1 mm** smallest cell and **4 mm** largest cell.
4. Keep the supplied air region. The face across the gap represents the **Next board (a stack)**. The covers are insulated and the channel ends are open. Replacing the neighbouring board with an opening would let air escape sideways.

## Separate the three temperatures

Press **F5**. Once the run finishes, check the **Standard air** results caption and check **Messages** for any iteration or grid warning. Open **Temperatures**.

1. Find **R1** near the inlet and **R40** near the outlet. Record their **Tj** readings.
2. In **Layers**, find **F.Cu**. Record both **T max** and **T mean**.
3. Subtract the ambient temperature from **T mean**. The front copper’s mean rise should be about **79.5 − 24.0 = 55.5 K**.

![The F.Cu row gives a peak of 96.1 °C and a mean of 79.5 °C. R40’s 99.7 °C reading belongs to the part.](vent-temperatures.png "0.9 36 25 3.4,0.8 72 14.5 7.1")

## Reduce every resistor to 90 mW

1. In **Scenarios**, select the saved **0.09 W a resistor (measured 27.4 K)** row. Press **Run Scenario**. This scales the board load from **13.2 W** to **3.6 W**. The value in the name is a measured board rise.
2. Under **Compare part**, choose **R1** and then **R40**. Where do you expect the largest reduction?

| Part | Base · 0.33 W each | Scenario · 0.09 W each | ΔT |
| --- | ---: | ---: | ---: |
| R1 · inlet end | 66.9 °C | 43.5 °C | −23.5 K |
| R40 · outlet end | 99.7 °C | 56.4 °C | −43.3 K |

FYTA calculates **ΔT** before rounding the temperatures. Click **Compare on Board** and drag the **Swipe** handle across **F.Cu**. Look at the bottom and top of the channel. Switch to **Change from design** to locate the greatest cooling.

![Full load is on the left. At the outlet the copper at the pointer cools by 38.3 K and R40 by 43.3 K.](vent-low-swipe.png)

R40 cools nearly twice as much as R1. Both lose the same **0.24 W** of local heating, but the air reaching R40 has also picked up less heat along the channel.

Return to **Temperatures** with the scenario active. Check that **F.Cu** now averages about **49.4 °C**, a **25.4 K** rise. Try the saved **0.18 W** row in **Scenarios** to test the intermediate load against the same base.

## Compare like with like

The experiment averaged nine thermocouples along the middle of each board, then averaged all eight boards. FYTA’s **T mean** covers the area of one layer on one board. Use it as a quick check. For the comparison below, use the board rises from [FYTA’s validation report, section 8](https://github.com/anarthrous-eda/FYTA/blob/75dc908dddb7ce34f44465eb813d5f09ae7eb0d8/docs/validation-report.md#8-vented-eight-board-module-beckermann).

| Per resistor | Measured rise | FYTA study | Prediction minus measurement |
| --- | ---: | ---: | ---: |
| 0.09 W | 27.4 K | 25.5 K | −1.9 K |
| 0.18 W | 43.8 K | 38.3 K | −5.5 K |
| 0.33 W | 67.2 K | 55.7 K | −11.5 K |

Thornton’s measurements appear in Beckermann, Smith and Pospichal (1994), Table 3. The ZIP includes the reference values. The study’s **55.7 K** and your **55.5 K** layer rise use different averages. Neither is R40’s junction temperature.

## Decide what to measure next

At 0.09 W per resistor the model reads about **7% low**. At 0.33 W it reads about **17% low**. A check at the lower load alone would understate the error at full power.

The validation study also found a higher outlet air speed in the model than in the experiment. Before changing package data, measure the outlet speed at full power and inspect the real channel for leads, wiring and obstructions. Extra resistance to airflow could explain why the hardware runs hotter.
