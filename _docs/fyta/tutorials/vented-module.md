Eight vertical boards stand **6.35 mm** apart in an enclosure open at the top and bottom. As the resistors warm the air, it rises through the gaps and draws fresh air in below. You’ll use one middle board to study the channel, then check the predictions against measurements of the complete module.

## Check the channel

1. Choose **File > Open Example > Validation: vented multi-board module**. For the download, extract the ZIP and open `Vented_Module.kicad_pcb` in **ExampleDesigns > Validation_Vented_Module**. Leave the matching `.fyta` beside it. Save a working copy with **Ctrl+Shift+S**.
2. On **Parts**, check for **40 resistors** at **0.33 W** each. Expect **13.2 W** on this board. Multiplying that load by eight would put the entire module’s power on one board.
3. Check **Conditions** for a vertical board in still air at **24 °C**. Under **Air model**, use **Solved air (CFD)**, **Standard** solve quality, **1 mm** smallest cell and **4 mm** largest cell.
4. Keep the supplied air region. The face across the gap represents the **Next board (a stack)**. The covers are insulated and the channel ends are open. Replacing the neighbouring board with an opening would let air escape sideways.

## Separate the three temperatures

Press **F5**. Once the run finishes, confirm **Solved air** in the results and check **Messages** for any iteration or grid warning. Open **Temperatures**.

1. Find **R1** near the inlet and **R40** near the outlet. Record their **Tj** readings.
2. In **Layers**, find **F.Cu**. Record both **T max** and **T mean**.
3. Subtract the ambient temperature from **T mean**. The front copper’s mean rise should be about **78.9 − 24.0 = 54.9 K**.

![Use the F.Cu mean for the layer rise. The 95.3 °C maximum applies to just the hottest point.](vent-layer.png "21.2 0.5 14.6 28.4")

The part junction, the hottest copper point and the layer average describe different places. Keep a separate column for each when you compare runs.

## Reduce every resistor to 90 mW

On **Scenarios**, select **0.09 W a resistor (measured 27.4 K)** and press **Run Scenario**. This scales the board load down to **3.6 W**. In the comparison table, find R1 and R40. The temperature in the scenario name is a measured board rise.

| Part | As designed | Scenario | Change |
| --- | ---: | ---: | ---: |
| R1 · inlet end | 66.7 °C | 43.3 °C | −23.4 K |
| R40 · outlet end | 98.8 °C | 55.8 °C | −43.0 K |

![Front copper in the two runs on one 25–100 °C scale. Air enters at the bottom. R40 benefits from the reduced heating of the air upstream.](vented-pair.png)

R40 cools nearly twice as much as R1. Both lose the same **0.24 W** of local heating, but the air reaching R40 has also picked up less heat along the channel.

## Compare like with like

The experiment averaged nine thermocouples along the middle of each board, then averaged all eight boards. FYTA’s **T mean** covers the area of one layer on one board. Use it as a quick check. For the comparison below, use the board rises from [FYTA’s validation report, section 8](https://github.com/anarthrous-eda/FYTA/blob/v1.5.0/docs/validation-report.md#8-vented-eight-board-module-beckermann).

| Per resistor | Measured rise | FYTA study | Prediction minus measurement |
| --- | ---: | ---: | ---: |
| 0.09 W | 27.4 K | 25.0 K | −2.4 K |
| 0.18 W | 43.8 K | 37.7 K | −6.1 K |
| 0.33 W | 67.2 K | 55.2 K | −12.0 K |

Thornton’s measurements appear in Beckermann, Smith and Pospichal (1994), Table 3. The ZIP includes the reference values. The study’s **55.2 K** and your **54.9 K** layer rise use different averages. Neither is R40’s junction temperature.

## Decide what to measure next

At 0.09 W per resistor the model reads about **9% low**. At 0.33 W it reads about **18% low**. A check at the lower load alone would understate the error at full power.

The validation study also found a higher outlet air speed in the model than in the experiment. Before changing package data, measure the outlet speed at full power and inspect the real channel for leads, wiring and obstructions. Extra resistance to airflow could explain why the hardware runs hotter.
