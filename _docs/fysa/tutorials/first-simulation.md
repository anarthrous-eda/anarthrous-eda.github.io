Use **What-if** mode for this tutorial. It simulates a link that you draw, so you do not need a board design. The link has a 3.3 V driver, 150 mm of 50 Ω line and a receiver.

## Place the driver, line and receiver

1. On the FYSA start page, find **What-if** and choose **New… > Blank**. If using the downloaded ZIP, choose **Open…** and select **First_Link.whatif** to start from the finished circuit.
2. A blank sheet opens with **Blocks** on the left. If it is hidden, click **Blocks** above the sheet. Double-click **Driver**, then **Transmission line**, then **Receiver**. FYSA names them **U1**, **T1** and **U2**. You can also drag a block onto the sheet.
3. Drag from the pin of U1 to the left pin of T1. Drag from the right pin of T1 to the pin of U2.

![Blocks opens and closes the palette on the left. Each block shows its main values underneath.](place-blocks.png "42.8 15.1 6.8 5.2,0.0 16.6 14.0 80.3")

![Drag from one pin to the next to draw a wire. Here U1 is connected to T1, and T1 still needs a wire to U2.](wire-pins.png)

## Set the values

Double-click a block to open its **Properties** in the **Inspector**, then select each of the others in turn. Leave the fields that are not listed as they are.

| Block | Field | Value |
| --- | --- | ---: |
| U1 | Low level | 0 V |
| U1 | High level | 3.3 V |
| U1 | Output resistance (per leg) | 15 Ω |
| U1 | Rise time and Fall time 10-90 % | 500 ps |
| T1 | Impedance Z0 | 50 Ω |
| T1 | Length | 150 mm |
| U2 | Input capacitance | 3 pF |
| U2 | Vinh | 2 V |
| U2 | Vinl | 0.8 V |

T1 should show a delay of **949 ps** beneath its symbol.

![U1 is selected. The Inspector shows an ideal driver with its levels, output resistance and edge times.](driver-setup.png "84.2 9.8 5.8 4.2,78.2 30.9 21.3 17.7")

## Send one edge along the line

1. Click the stimulus button in the toolbar, to the left of **Sweeps…**. Set **Stimulus** to **step**. The driver now sends one rising edge, and a falling edge once the line has settled.
2. Return to **Schematic**. With **Auto-run** ticked, the **Live** engine runs a moment after each change. The first run opens **Probe**, with the results below the schematic.
3. Open **Waveforms**. In the list of signals, tick **U1.out** and **U2.in**.
4. Hold **Ctrl** and drag a box around the first edge to zoom in. Turn on **Cursors**, then place cursor **A** where U1.out starts to rise and **B** where U2.in starts to rise.

![Cursor A marks the edge at the driver and B marks its arrival at the receiver. The difference is the delay of the line.](step-travel.png)

The cursors should be about **0.95 ns** apart. This is the time the edge takes to travel 150 mm. FYSA shows this travel as the delay between two probes. It does not animate the wave along the line.

## Find the reflections

Look at the two traces again and follow the edge.

1. U1.out rises to about **2.5 V** and pauses. The 15 Ω driver and the 50 Ω line divide the 3.3 V.
2. The edge reaches U2. Almost no current flows into the receiver, so the voltage nearly doubles. U2.in reaches **5.19 V**.
3. The reflection returns to U1 about **1.9 ns** after the edge left. The 15 Ω driver is lower than the line impedance, so it sends an inverted reflection back. U2.in falls, then rings.

The badge under U2 reads **FAIL**. Open **Table** for the details. The overshoot is **1807.5 mV**.

![The Table reports the overshoot, flight time and rise time for the step.](step-table.png)

The simple receiver has no protection diodes. A real input may limit this voltage, but its diodes would carry the current. An [IBIS model](../ibis-buffers/) includes them.

## Check the eye with a PRBS

A PRBS is a repeatable pattern that looks random. It tests each bit after many different earlier bits.

1. Click the stimulus button again. Set **Stimulus** to **prbs**, **Bit rate** to **500 Mb/s**, **PRBS order** to **7** and **Bits** to **127**.
2. Return to **Schematic** and open the **Eye** tab below it. Set **Receiver** to **U2.in**.

![A PRBS7 pattern repeats after 127 bits, so 127 bits covers the whole pattern once.](stimulus-prbs.png "13.9 10.9 85.1 49.6")

The reflections from earlier bits change the level of each new bit. The eye is **951 mV** high and only **0.24 UI** wide. One UI is the length of one bit, here 2 ns. The result is still **FAIL**.

## Add a series resistor

The driver and a series resistor should add up to about 50 Ω. With a 15 Ω driver, 33 Ω is a close standard value.

1. Click **Compare** above the schematic. This keeps the present result as **A**.
2. Open **Blocks** and drag **Resistor** onto the wire between U1 and T1. Release it when the wire is highlighted. FYSA inserts it in the wire.
3. Set R1 to **33 Ω**. The new result is **B**.
4. In the **Inspector**, open **Receivers**. The worst margin of U2 has risen from **−316.8 mV** to **799.9 mV**.

![R1 sits next to the driver. Receivers lists the margins before and after the change.](link-33r.png "73.2 21.5 26.6 27.5")

![Drag the divider. The original link is on the left and the link with 33 Ω is on the right.](eye-direct.png "compare|eye-33r.png|Direct|33 Ω|50")

## Check your results

| Reading | Stimulus | Direct | With 33 Ω |
| --- | --- | ---: | ---: |
| Overshoot | Step | 1807.5 mV | 70.3 mV |
| Highest voltage at U2 | Step | 5.19 V | 3.37 V |
| Eye height | PRBS7, 500 Mb/s | 951 mV | 3300 mV |
| Eye width | PRBS7, 500 Mb/s | 0.24 UI | 0.95 UI |
| Worst margin | PRBS7, 500 Mb/s | −316.8 mV | 799.9 mV |
| Result | PRBS7, 500 Mb/s | FAIL | pass |

Click **Clear A** to leave the comparison. Save the link with **Ctrl+Shift+S**. The file stores the circuit and its stimulus. Next, [set up a differential pair](../differential-eye/) or [use an IBIS model](../ibis-buffers/).
