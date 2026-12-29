This tutorial uses **Board mode**. The **Impedance** tab plots the impedance of each section of a route from the driver to the receiver. It adds a simulated TDR, which shows what a time-domain reflectometer with a 35 ps edge would read. The example uses three signals on the demo board: a differential pair, a signal with two vias and a trace that changes width.

## Compute the impedances

1. On the FYSA start page, choose **Try an example board… > Demo board**. If using the downloaded ZIP, extract it, choose **Open Design…** and select **Demo_Board.kicad_pcb**.
2. Open **Impedance** and click **Compute impedances**.
3. Drag the divider under the table upwards to make the plot larger.

The table has a row for each net, layer and trace width. **Target** comes from the name of the net class. **SPI_50Z** gives 50 Ω, and **LVDS_100Z_DIFF** gives 100 Ω differential. The tolerance is ±10% unless you change it in **Class targets…**.

## Plot a differential pair

Select **LINK_P**. FYSA finds the other leg, **LINK_N**, and plots both as a pair under **Along the path**.

![Compute impedances fills the table. Selecting LINK_P plots the pair from U1 to J2.](route-pair.png "0.4 11.2 10.2 3.7,0.8 42.8 90.4 3.5")

| Part of the plot | Meaning |
| --- | --- |
| **Section Zdiff** | Differential impedance of each section, from the field solver |
| **TDR · 35 ps** | Simulated TDR from the driver end |
| Shaded band | The target and its tolerance |
| Bar below the plot | Layer and trace width along the route |

Most of the pair is at **99.5 Ω**. The sections at **112.5 Ω** and **115.0 Ω** are short lengths at the ends and the bend, where the legs are further apart. FYSA counts **6 sections outside target**. Click that button to step through them. The net still passes, because the table compares the average over the coupled lengths, **99.4 Ω**.

## Read the TDR

The TDR differs from the sections in three ways.

- **It blurs short features.** With a 35 ps edge, anything shorter than about 3 mm on this pair is smoothed out. The 0.3 mm sections at the bend hardly show.
- **It includes the pads.** The pads at U1 and J2 are wider than the traces, so the TDR dips at both ends. It starts at **86.7 Ω**.
- **It rises along the line.** Series loss adds to the reading, as on a real instrument. At 30 mm the TDR reads **101.4 Ω** over a section of 99.5 Ω.

Use the sections to check the trace geometry against the target. Use the TDR to compare with a measurement.

## Find the vias on a signal

Select a row of **SPI_CS**. This signal changes from F.Cu to B.Cu and back. Dotted lines mark **Via 1** and **Via 2**.

![SPI_CS has the same trace impedance on both layers. The TDR rises at each via.](route-vias.png)

Both trace layers are at **50.1 Ω**. The TDR peaks at **59.5 Ω** just after Via 1, so the change of layer causes the mismatch and not the trace width. There is no ground via close by for the return current. [Vias, plane gaps and Solve in 3D](../../guide/board-vias/) describes the via settings and how to solve this via in 3D.

## Mark a position on the board

1. Move the cursor over the plot. The line below it gives the section impedance, the TDR, the layer and the width.
2. Click at the TDR peak after Via 1. The cursor stays there and the button at the lower right reads **Pinned**.
3. Open **Board**. A yellow ring marks the same position on the copper.

![The ring marks the position of the pinned cursor on SPI_CS.](route-board.png "59.4 53.9 3.2 5.0")

## Check the changes of width

1. Return to **Impedance**. **STEPPED** has no target, because its net class has none.
2. Enter **50** in the fallback target box, to the right of **Class targets…**. It applies ±10% to every net without a target of its own.
3. Select a row of **STEPPED**.

![The fallback target applies to STEPPED. Two of its three widths fail.](route-steps.png "75.0 11.2 7.3 3.7,0.8 28.8 90.4 10.5")

The trace starts at 0.19 mm wide, narrows to 0.08 mm, widens to 0.125 mm and returns to 0.19 mm. A narrower trace has a higher impedance. The two narrow sections fail the 50 Ω target. The TDR changes gradually at each step because of its 35 ps edge.

FYSA saves the fallback target with the project. Clear the box to remove it.

## Check your results

| Signal | Position | Section | TDR |
| --- | ---: | ---: | ---: |
| LINK_P / LINK_N | 30 mm | 99.5 Ω | 101.4 Ω |
| SPI_CS, after Via 1 | 11 mm | 50.1 Ω | 59.5 Ω |
| STEPPED, 0.19 mm wide | 6 mm | 51.4 Ω | 51.6 Ω |
| STEPPED, 0.08 mm wide | 18 mm | 73.4 Ω | 73.7 Ω |
| STEPPED, 0.125 mm wide | 30 mm | 62.2 Ω | 63.5 Ω |

The section impedances take the reference planes as solid. The TDR is a simulation, so confirm a critical route by measurement.

## Use another board

Open your own design and set the [driver and receiver pins](../../guide/board-signals/), which give the direction of the plot. If the names of your net classes do not include an impedance, enter the targets in **Class targets…**.

The plot on the [FYSA product page](../../../) shows the PCIe transmit pair of the Raspberry Pi Compute Module 5 IO Board. To repeat it, download the KiCad files from [Raspberry Pi](https://pip.raspberrypi.com/categories/1098-design-files), compute the impedances and select **/CM5_HighSpeed/PCIE_TX_P**.

To see the field around a trace pair, use the [cross-section calculator](../field-plot/). To see how a signal’s edges behave, [simulate a routed signal](../routed-signal/).
