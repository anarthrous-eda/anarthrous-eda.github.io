This tutorial uses **What-if mode**, so you do not need a board. LVDS sends each bit as the difference between two wires. One LVDS link shows how bit rate, termination and length change the eye.

## Open the LVDS link

1. On the FYSA start page, find **What-if** and choose **New… > LVDS point to point**. If using the downloaded ZIP, choose **Open…** and select **LVDS_Link.whatif**.
2. Save a working copy with **Ctrl+Shift+S**.
3. Double-click **TX**. Check that **Differential** is ticked. The upper pin is **P** and the lower pin is **N**. Each leg has its own wire.

![TX is selected. P and N have separate wires, and the eye is already up to date.](lvds-window.png "82.2 24.7 16.4 2.8,74.6 30.9 24.0 17.7")

## Check the transmitter and receiver

The open-circuit swing is the voltage between the two legs with nothing connected. The 100 Ω termination loads the driver, so the receiver sees less. With 40 Ω in each leg, the level is 0.7 × 100 / (100 + 80), or **0.39 V**.

![The driver is on the left. The receiver is on the right, with 100 Ω across the pair and a threshold of 0.1 V.](diff-ends.png "2.8 35.2 43.5 15.5,52.1 50.1 45.5 15.5")

The receiver needs a difference above **+0.1 V** for a one and below **−0.1 V** for a zero.

## Read the eye at 800 Mb/s

Open the **Eye** tab below the schematic. The stimulus is a PRBS7 pattern at **800 Mb/s**. Find **Height** and **Width** above the plot. They should read about **0.737 V** and **0.995 UI**.

Open **Table** and find **Worst margin**. It should be **268.4 mV**. This is the smallest distance from the signal to a threshold at the sampling point.

## Raise the bit rate

1. Click the stimulus button in the toolbar and set **Bit rate** to **3200 Mb/s**.
2. Return to **Schematic** and look at the eye again.

![The 800 Mb/s eye is on the left and the 3.2 Gb/s eye is on the right. Shorter bits leave less time to settle.](lvds-eye-800.png "compare|lvds-eye-3200.png|800 Mb/s|3.2 Gb/s|50")

The height falls to **424 mV** and the margin to **108.9 mV**. The 250 ps edges now fill most of a 312.5 ps bit.

## Remove the termination

1. Select **RX**. Make a note of **On-die termination across the pair**, then set it to **0**. This leaves the pair open.
2. Compare the eye with the previous one.

![The terminated pair is on the left and the open pair is on the right. The open pair is taller but its crossings spread.](lvds-eye-3200.png "compare|lvds-eye-open.png|100 Ω|Open|50")

The eye is taller at **562 mV**, because nothing loads the driver. It is also narrower, at **0.73 UI** instead of 0.86 UI. Reflections move the crossings, which leaves less time to sample each bit. Put the termination back to **100 Ω**.

## Sweep the line length

1. Select **T1** and click **⇄** beside **Length**.
2. Enter `150, 300, 600` for **Values** and click **OK**.
3. Open **Table**. There is one row for each length.

![Each value in the list becomes one run. The parameter name starts with the block, T1.](sweep-dialog.png)

![The 600 mm run fails. Select a row to show that run on the plots.](sweep-table.png)

Open **Eye** and use **Run** to switch between the lengths. The line’s loss grows with length and removes more of the fast edges than of the steady levels.

![The 150 mm line is on the left and the 600 mm line is on the right.](lvds-eye-3200.png "compare|lvds-eye-600.png|150 mm|600 mm|50")

## Check your results

| Setup | Eye height | Eye width | Worst margin | Result |
| --- | ---: | ---: | ---: | --- |
| 800 Mb/s, 150 mm | 737 mV | 0.995 UI | 268.4 mV | pass |
| 3.2 Gb/s, 150 mm | 424 mV | 0.86 UI | 108.9 mV | pass |
| 3.2 Gb/s, 150 mm, no termination | 562 mV | 0.73 UI | 165.1 mV | pass |
| 3.2 Gb/s, 300 mm | 303 mV | 0.80 UI | 48.1 mV | pass |
| 3.2 Gb/s, 600 mm | 124 mV | 0.63 UI | −39.2 mV | FAIL |

The open pair passes on margin, although its width is worse. Check the height, width and margin together. This result covers the thresholds only. To test the shape of the opening as well, choose an [eye mask](../../guide/eye-masks/).

Next, [replace the ideal ends with IBIS models](../ibis-buffers/) or read more about [eye diagrams and margins](../../guide/eye-diagrams/).
