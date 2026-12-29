This tutorial starts in **Board mode**. The **Impedance** tab has a calculator that solves one trace, or a pair, on any copper layer of the stackup and draws its electric field. The example is an edge-coupled microstrip pair, 0.127 mm wide with a 0.253 mm gap. The calculator takes the copper and dielectrics from the open design, so the pair does not have to be routed on it.

## Open the calculator

1. On the FYSA start page, choose **Try an example board… > Demo board**. If using the downloaded ZIP, extract it, choose **Open Design…** and select **Demo_Board.kicad_pcb**.
2. Open **Impedance**. You do not need to click **Compute impedances** for this tutorial.
3. Below the table, select **Calculator**.
4. Drag the divider under the table upwards to make the plot larger.

## Solve the pair

1. Set **Layer** to **F.Cu**.
2. Enter **0.127** in **Width (mm)** and **0.253** in **Pair gap (mm)**.
3. Click **Solve**. The impedances appear beside **Result** and the field plot follows.

**Pair drive** is available after a pair has been solved. It starts at **Odd mode (+1 V / −1 V)**, which is the drive of a differential signal.

![Calculator is beside Along the path. The settings and the Result are on the left and the odd-mode field is on the right.](field-window.png "8.4 27.2 5.9 3.4,0.5 30.2 23.1 46.0")

**Result** should show a differential impedance, **Zdiff**, of **112.81 Ω**. **Z0** is the impedance of one trace with the other absent, here **61.80 Ω**.

## Read the field plot

| Part of the plot | Meaning |
| --- | --- |
| Colour | Field strength in V/mm, on a logarithmic scale |
| Lines with arrows | Field lines, from positive to negative |
| Thin lines without arrows | Equipotentials, which join points at the same voltage |
| Dashed horizontal lines | Boundaries between dielectrics, including the soldermask |
| Solid bar at the bottom | The reference plane, here In1.Cu |

The field is strongest at the corners of the traces and in the dielectric below them. Some field lines run from the positive trace to the negative trace. The others end or start on the plane.

Move the cursor over the plot to read the field strength and the potential below it. Click to pin the cursor. Midway between the traces, the potential is close to **0 V**.

**Field lines** and **Equipotentials** above the plot hide or show each set of lines. The list beside **Lock scale** changes the colours. FYSA remembers the choice.

The plot shows more of the cross-section when its panel is wider.

## Compare odd and even mode

Set **Pair drive** to **Even mode (+1 V / +1 V)**. FYSA solves the field again.

![Drag the divider. Odd mode is on the left and even mode is on the right. Each plot has its own colour scale.](field-odd.png "compare|field-even.png|Odd mode|Even mode|50")

Both traces are now at the same voltage, so no field lines join them. All the lines go to the plane or away from the board. The potential midway between the traces, at half their height, is about **0.44 V**.

The capacitance between the traces has no effect when they move together. This is one reason why **Zeven** is higher than **Zodd**. **Pair drive** changes only the plot. **Result** always gives both impedances.

To use one colour scale for both plots, click **Lock scale** before you change the drive.

## Change the gap

Set **Pair drive** back to **Odd mode (+1 V / −1 V)**. Enter each gap from the table below and click **Solve**.

As the gap closes, more of the field runs between the traces and Zdiff falls. As it opens, Zdiff approaches twice Z0, which is **123.6 Ω**.

## Save the plot

Open the **•••** menu above the plot and choose **Save graph…**. **Copy graph with cursors** puts the plot on the clipboard.

## Check your results

These values are for a 0.127 mm pair on F.Cu of the demo board.

| Pair gap | Zdiff | Zodd | Zeven |
| ---: | ---: | ---: | ---: |
| 0.127 mm | 99.21 Ω | 49.61 Ω | 72.45 Ω |
| 0.253 mm | 112.81 Ω | 56.40 Ω | 66.88 Ω |
| 1 mm | 122.44 Ω | 61.22 Ω | 62.38 Ω |

The calculator takes the reference plane as solid and the traces as rectangles. It does not include copper poured beside the pair. [Impedance and coupling](../../verification/impedance/) compares the solver with exact results and other field solvers.

## Use another board

Open your own design and enter the width and gap of your pair. The result depends on the stackup, so check **Stackup** first.

The field plot on the [FYSA product page](../../../) uses a 0.147 mm wide pair with a 0.15 mm gap on F.Cu of the Raspberry Pi Compute Module 5 IO Board. Its reference plane is 0.09 mm below the traces, compared with 0.12 mm on the demo board, so the field and impedances differ. To repeat it, download the KiCad files from [Raspberry Pi](https://pip.raspberrypi.com/categories/1098-design-files) and follow the same steps with that width and gap.

Next, [plot the impedance along a routed signal](../impedance-along-route/).
