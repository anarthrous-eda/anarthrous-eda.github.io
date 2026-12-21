The QFN board has eight nominal **100 nF** parts. Their package model puts self-resonance near **25 MHz**. Follow C1 down to the internal planes to see why the mounted part behaves differently.

This public KiCad example also appears in the thermal tutorials. Its name describes a thermal test. Here you'll set up a separate **1 V, 1 A** electrical exercise. These values describe the test circuit only.

## Add a supply at the C1 pads

1. Extract the ZIP. In **FYPA AC + DC** open `KiCad_QFN_10W.kicad_pro`. The board has no FYPA supply or load instructions. Stay on **Board** and press **E**.
2. Turn on **Components** and **Designators**. Zoom to **C1**, the upper of the two capacitors on the left of U1. Click its body.
3. Set **PDN role** to **SOURCE**, **Voltage (V)** to `1` and choose **Two nets**. Set **P net** to `VCC` and **N net** to `GND`. Use all the pins on each net and choose **Apply**.

![Use the C1 pad pair as the connection point for an external test supply.](portC1.png "27 10 71 13,1 39 97 29")

Think of a pair of test wires soldered across the pads. The supply connects in parallel with C1. Leave C1 fitted and included in the capacitor check.

## Put the load on U1

Select **U1**. Choose **SINK**, **1 A** and **Two nets** with the same polarity. Use **all eight VCC** pins and **all thirteen GND** pins. The 1 A is shared across the group. Choose **Apply**, exit **Edit** and press **F5**.

![Use both pin groups on U1. The counts provide a quick check of the net selection.](portU1.png "22 10 75 14,15 63 82 11")

In **Topology**, check for a path from C1 to U1. Save a working `.fypa` project with **Ctrl+S**. You'll reuse the supply, load and probe in the [impedance sweep](../impedance/).

## Follow the escape vias

Open **Capacitors** and select **Run capacitor check**. Clear any filters. Check for **C1 to C8**, all ticked, each **0.1 µF** in an **0402** package. The library supplies **0.4 nH** of equivalent series inductance (ESL) and **28 mΩ** of equivalent series resistance (ESR).

![Check the set of included parts and the model values on the C1 row.](cap-parts.png "7 12 27 84,67 12 31 19")

Scroll right. C1 has one via on each side of the loop. The via centres are **2.9 mm** apart. The pair connects `In2.Cu` to `In1.Cu`. The first estimate **L1** is about **2.364 nH**. Keep the first-tier result for this exercise.

![The loop estimate and single-via flag explain the Marginal rating. Hover the rating for details.](cap-rating.png "16 2 16 22,60 2 39 22")

## Estimate the mounted resonance

Open **Cap Models > Groups**. Read **C eff** and **SRF**. The default model gives about **99.48 nF** and **25.16 MHz**. Use **f = 1 ÷ (2π√(LC))** with inductance in henries and capacitance in farads.

| Model for one part | Inductance | Estimated resonance |
| --- | ---: | ---: |
| Package alone | 0.400 nH | 25.2 MHz |
| Package plus loop | 2.764 nH | 9.60 MHz |

The chart at the top uses this single series RLC approximation with fixed ESR. It explains the shift in the minimum. A complete rail also includes the other seven parts, the planes and the regulator. Run the sweep before deciding whether the rail meets a target.

> If a measured model already includes its mounting, tell FYPA in **Cap Models**. Adding L1 again would count the same connection twice.
