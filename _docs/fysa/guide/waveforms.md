In **SI Lab**, the **Waveforms** tab shows voltage against time at any pin. Use a **step** stimulus to see one edge travel along the line and reflect. For a routed design, see [the edge plot on Signal Integrity](../board-run/index.html#read-an-edge-and-its-reflections).

## Choose probes

Open the **Waveforms** tab below the schematic. If you cannot see it, click **Probe** above the schematic. The list on the left holds every pin. Tick the driver output and the receiver input to compare the two ends.

With **Follow selection** ticked, the plot shows the pins of the block that you select on the schematic. Click a pin to see it alone, and **Shift-click** another to add it. Click the pin icon beside a signal to keep it on the plot when the selection changes.

For a differential pair, choose **Differential voltage** for the difference, or **P, N and common mode** for each wire.

![Each leg and the common mode have their own trace.](lvds-legs.png "0.0 85.6 16.9 8.4")

**Receiver thresholds** draws the limits as dashed lines. **Split traces** gives each probe its own axes. Right-click a trace to change its colour, pattern or width.

## Measure the travel time

Hold **Ctrl** and drag a box around the edge to zoom in. **Fit graph** returns to the whole plot. Turn on **Cursors**. Place **A** on the edge at the driver and **B** on the edge at the receiver. The difference is the delay of the line.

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

## Measure a block

Open **Inspector > Measurements** and select a block. The table gives the highest and lowest voltage, rise time and overshoot at each of its pins.

![T3 is selected. Its two ends have the same colours on the schematic, in the table and on the plot.](measurements.png "72.9 17.6 27.1 50.5")

For a line, **Model delay** is the one-way delay of the line itself. **50% crossing** is the delay measured between the two waveforms. Reflections can make them differ.

## Read the numbers

**Table** measures the same traces.

| Column | Meaning |
| --- | --- |
| **Overshoot** | Highest voltage above the settled high level |
| **Undershoot** | Lowest voltage below the settled low level |
| **Flight** | Time from the driver pin to the receiver’s middle threshold |
| **Rise 20-80** | Rise time of the first edge at the receiver |

**Flight** starts early in the driver’s edge and includes the time that the receiver’s edge takes to reach its threshold. It is therefore longer than the delay of the line alone. You can read it with a step or a data pattern.
