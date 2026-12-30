An eye diagram lays every bit of a pattern on top of the others. The clear area in the middle shows how much voltage and time the receiver has to read each bit. This page covers the **Eye** tab in **SI Lab**. For a routed design, see [Run a board and read the results](../board-run/).

## Open an eye

1. Set the stimulus to **prbs** with your bit rate. See [Patterns and bit rates](../stimulus/).
2. Open the **Eye** tab below the schematic.
3. Choose the **Receiver**. If there are several corners or sweep values, choose the **Run**.

![Receiver and Run choose the data for the eye. Height and Width are above the plot.](sweep-eye-tab.png "3.6 5.0 51.6 6.1")

A **step** has no eye, because it has no repeating bits.

## Read the opening

The horizontal axis is in unit intervals. One **UI** is the length of a bit. At 800 Mb/s, 1 UI is 1.25 ns.

| Feature | What it shows |
| --- | --- |
| **Height** | Voltage opening between the lowest one and the highest zero |
| **Width** | Time opening between the crossings |
| Thick top and bottom | Levels that depend on earlier bits, from loss or reflections |
| Spread crossings | Edges that arrive early or late |

The brightness shows how often traces pass through a point. **VIL / VIH** shows the receiver’s limits.

![The 800 Mb/s eye is on the left. At 3.2 Gb/s the same link has less time to settle.](lvds-eye-800.png "compare|lvds-eye-3200.png|800 Mb/s|3.2 Gb/s|50")

## Read the margins

The badge under each receiver shows **PASS** or **FAIL** with its worst margin. **Table** gives the details for every run.

- **High margin** is the lowest one minus **Vinh**.
- **Low margin** is **Vinl** minus the highest zero.
- **Worst margin** is the smaller of the two. The receiver fails if it is negative.

For a differential pair, the limits are plus and minus the **Differential threshold**. FYSA takes these readings at the best sampling point in the bit.

Use a data pattern for margins. With **step**, the reading starts as the edge crosses the threshold, so a clean edge can show a margin of only a few millivolts.

## Know what the eye includes

The eye includes loss, reflections, crosstalk from drivers in the link and any difference between the legs. With **Accurate** and IBIS drivers on modelled supply rails, it also includes the effects of supply noise on the drivers. Use [Compare ideal](../../tutorials/simultaneous-switching/) to isolate that change. Allow separate margins for random jitter and the receiver clock.

The result compares the signal with the receiver’s thresholds. It does not check the setup and hold times of a part. To test the shape of the opening, choose an [eye mask](../eye-masks/).
