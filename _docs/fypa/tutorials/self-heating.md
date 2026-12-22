A track carrying 2 A heats up. Its resistance rises, so it dissipates more power at the same current. You'll solve this feedback and ask whether improving board cooling can keep U2 above **4.970 V**.

## Start from an isothermal result

Open `KiCad_Sandbox.kicad_pro`. On **Board**, press **E**, select U2 and choose **Unlock to edit**. Set **Current** to `2` and **Min V** to `4.97`. Keep **Two nets** on `+5V` and `GND`. Choose **Apply** and exit the editor.

In **Properties**, use **20 °C**, **Standard** quality, 35 µm copper and **Coupled electro-thermal solve** off. Run with **F5**. Read U2-1 and U2-2 on **Nodes**. The difference is about **4.96452 V**.

![At a fixed copper temperature the circuit is already about 5.48 mV below the minimum.](high-loop.png "58 49 25 22")

This is a useful lower bound on loss for the cooling cases below. If the copper stays at or above 20 °C, removing the extra heat alone cannot recover the missing voltage.

## Turn on feedback

1. From **Board**, press **W**, then **New scenario…**. Name it `Still air`. FYPA opens **Properties** for the new scenario.
2. Turn **Coupled electro-thermal solve** on. Set **Board heat transfer coefficient** to `20` in **W/(m²·K)**. This single coefficient represents both faces together.
3. Keep **Spread heat across the board** on. Choose **Run Scenario**. Read the pins on **Nodes** and **Max temperature rise** in the **Scenarios** panel on **Board**.

![Set the combined cooling coefficient once. Keep heat spreading on in both scenarios.](heat.png "32 5 66 25,33 36 15 25,32 68 66 25")

The peak rise is about **7.76 °C** above 20 °C. The feed loses about **30.95 mV**, up from **30.08 mV**. Using the peak temperature everywhere would overestimate the loss because the track ends run cooler.

## Improve the cooling

Create a second scenario from the same 2 A base. Turn coupling **on again**, leave spreading on and set the coefficient to `60`. These coefficients are two assumed operating conditions. Use measured or independently estimated cooling for your own board.

![Temperature rise on B.Cu with the same 2 A load. Both views use the same 0 to 5 °C scale. The circles mark the return vias.](rise-20.png "compare|rise-60.png|20 W/(m²·K)|60 W/(m²·K)|50")

| Operating condition | Peak rise on F.Cu | Peak rise on B.Cu | Across U2 |
| --- | ---: | ---: | ---: |
| Fixed 20 °C | — | — | 4.96452 V |
| 20 W/(m²·K) | 7.76 °C | 4.50 °C | 4.96362 V |
| 60 W/(m²·K) | 4.77 °C | 1.69 °C | 4.96399 V |

## Separate two design decisions

The higher coefficient removes about **3 °C** from the hottest copper but recovers only **0.37 mV** at U2. The shortfall is still about **6 mV**. Repeating the higher cooling case at **Accurate** quality gives about **4.96399 V** again.

For the electrical problem, compare a [thicker feed](../copper-weight/) at the actual 2 A load or investigate a wider route. For the thermal problem, retain the cooling assumption and peak copper rise with the result. This model estimates copper self-heating. A component junction check also needs its internal losses and thermal path.
