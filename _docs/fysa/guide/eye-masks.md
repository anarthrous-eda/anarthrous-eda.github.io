An eye mask is a shape in the middle of an eye that the signal must stay out of. It tests height and width together. You can use one on the **Eye** tab in **SI Lab**, and on **Signal Integrity** and **Channels** in **Board mode**.

## Choose a mask

1. Open an eye. See [Eye diagrams and margins](../eye-diagrams/).
2. Choose a mask in **Eye mask**, above the plot. FYSA judges the eye again without a new simulation.

| Choice | Use |
| --- | --- |
| **No mask** | Judges the thresholds only |
| **From the interface profile** | The mask of the interface that a board pair is matched to, if FYSA has one. Board mode only |
| **Typed-in mask** | A shape from your part’s data sheet |
| Built-in masks | USB 2.0, PCIe 1.x, QSGMII, HDMI 1.3 and others |

![The eye clears the typed-in mask by 39%. The line above the plot gives the result.](eye-mask.png "55.1 5.9 44.9 7.2,0.0 12.7 100.0 5.1")

## Read the result

The percentage is how far the mask can grow before a bit touches it. A negative value means that it must shrink. The line also gives the smallest distance in mV and in UI. The **Mask** button on the plot shows or hides the shape.

This example is the LVDS link at 3.2 Gb/s. The smallest distances are **73.3 mV** and **0.117 UI**.

## Type in a mask

Click **Mask settings…** and set **Mask** to **Typed-in mask**.

| Field | Meaning |
| --- | --- |
| **Starts at** | Time in the bit where the mask begins |
| **Full height from** | Time where it reaches its full height |
| **Inner voltage ±** | Height of the mask above and below the middle |
| **Outer voltage ±** | Highest and lowest voltage allowed. **none** leaves it out |
| **The eye is at** | Where on the link the eye is measured |
| **Transmitter jitter** | Widens the mask by this much in total |

![These values make a six-sided mask, 200 mV high and 0.6 UI wide.](mask-dialog.png)

Equal values in **Starts at** and **Full height from** make a rectangle. A **Full height from** of 0.5 UI makes a diamond.

## Use a built-in mask

A built-in mask belongs to one bit rate and one test point, such as the pins of the receiver or its connector. On any other eye, FYSA draws it dashed and reports **not judged**. Check the bit rate first, then **The eye is at**.

The USB 3 and HDMI 2.0 masks are judged only on **Channels**. They apply to the eye at a bit error ratio, after the receiver’s equaliser. Set the [jitter and equaliser](../board-run/index.html#allow-for-jitter-and-an-equaliser) before you use them. The LPDDR4 masks are used only by the DDR check on the command line.

## Know the limits of a mask result

The simulated bits have no random jitter or noise. An eye that clears a mask is therefore not a compliance result. On **Channels**, the mask is one of the checks behind the verdict. On **Signal Integrity**, it is shown beside the net’s own result and does not change it.
