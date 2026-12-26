In **What-if mode**, the **Waveforms** tab shows voltage against time at any pin. Use a **step** stimulus to see one edge travel along the line and reflect. For a routed design, see [the edge plot on SI](../board-run/index.html#read-an-edge-and-its-reflections).

## Choose probes

Open **Results > Waveforms** and tick pins in **Probes**. Tick the driver output and the receiver input to compare the two ends. **Follow selection** also shows the pins of the block that you select on the schematic.

For a differential pair, choose **Pairs as Vp - Vn** for the difference, or **Pairs as legs + common mode** for each wire.

![Each leg and the common mode have their own trace.](lvds-legs.png "0.0 90.2 18.6 5.6")

**Receiver thresholds** draws the limits as dashed lines. **Split traces** gives each probe its own axes.

## Measure the travel time

Turn on **A/B**. Place **A** on the edge at the driver and **B** on the edge at the receiver. The difference is the delay of the line.

![The difference between A and B is 0.95 ns for 150 mm of line.](step-travel.png)

To see the signal part of the way along, split the line into two blocks whose lengths add up to the original. Then probe the point between them. FYSA shows the travel as a delay between probes and has no animation of the wave.

## Identify a reflection

A change of impedance sends part of an edge back. Its delay tells you where the change is.

| Shape | Likely cause |
| --- | --- |
| Receiver overshoots, then rings | The driver resistance is lower than the line impedance |
| Receiver rises in steps | The driver resistance is higher than the line impedance |
| Driver pin pauses at a middle level | Normal at the start of a long line, before the reflection returns |
| Short dip after the edge | A capacitance or stub on the line |

A pause at the driver lasts for one round trip. Divide it by two and by the delay per millimetre to find the distance. At **6.33 ps/mm**, a pause of 1.9 ns is about **150 mm**.

![With a 33 Ω series resistor, the receiver rises once and settles. The driver pin still pauses for one round trip.](step-33r.png)

## Read the numbers

**Table** measures the same traces.

| Column | Meaning |
| --- | --- |
| **Overshoot** | Highest voltage above the settled high level |
| **Undershoot** | Lowest voltage below the settled low level |
| **Flight** | Time from the driver pin to the receiver’s middle threshold |
| **Rise 20-80** | Rise time of the first edge at the receiver |

Read **Flight** with the **step** stimulus. With a data pattern, a line longer than about one bit can match an edge with the wrong bit and show a time that is too short.

**Flight** includes the time that the receiver’s edge takes to reach its threshold, so it is longer than the delay of the line alone.
