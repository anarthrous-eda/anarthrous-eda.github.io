In **What-if mode**, a driver is a block at the transmitting end of a link. It can be an ideal source that you describe with a few numbers, or an [IBIS model](../ibis-models/) of a real part. For a pin on a routed design, see [Set board drivers and receivers](../board-signals/).

## Add a driver

Double-click **Driver** in **Blocks** and connect it to the line. Double-click the new block to open its **Properties**, then choose **ideal** or **ibis** for **Model**. For a pair, tick **Differential**.

## Describe a single-ended driver

Leave **Differential** unticked and enter the values below.

| Field | Default | Meaning |
| --- | ---: | --- |
| **Low level** | 0 V | Output for a zero with no load |
| **High level** | 3.3 V | Output for a one with no load |
| **Output resistance (per leg)** | 40 Ω | Resistance between the source and the pin |
| **Rise time 10-90 %** | 500 ps | Time from 10% to 90% of a rising edge |
| **Fall time 10-90 %** | 500 ps | Time from 90% to 10% of a falling edge |

![The levels, resistance and edge times describe an ideal single-ended driver.](driver-setup.png "78.2 30.9 21.3 17.7")

A data sheet may give a 20–80% edge. For a straight ramp, multiply it by **1.33** to get the 10–90% time.

If you only know the drive current, estimate the resistance. Divide the voltage lost in the output by that current. For example, a pin that falls 0.4 V below its supply at 12 mA has a resistance of about **33 Ω**.

## Describe a differential driver

Tick **Differential**. The two levels are replaced by a swing and a common mode.

| Field | Default | Meaning |
| --- | ---: | --- |
| **Open-circuit swing \|Vp-Vn\|** | 0.7 V | Difference between the legs with no load |
| **Common mode** | 1.2 V | Average voltage of the two legs |
| **Output resistance (per leg)** | 40 Ω | Resistance in each leg |
| **Skew of N after P** | 0 ps | Delay of the negative leg |

![The driver is on the left. Its swing is quoted with no load, so the receiver sees a smaller value.](diff-ends.png "2.8 35.2 43.5 15.5")

A data sheet normally gives the swing into 100 Ω. Convert it to the open-circuit value with this formula, where R is the termination and Rout is the resistance of one leg.

`Open-circuit swing = loaded swing × (R + 2 × Rout) / R`

For a loaded swing of 0.35 V with 100 Ω and 40 Ω per leg, enter **0.63 V**.

## Choose what the driver sends

The [stimulus](../stimulus/) belongs to the whole link. Each driver then has its own options.

| Field | Use |
| --- | --- |
| **Data** | **main** sends the stimulus. **other** sends an unrelated pattern. **quiet low** and **quiet high** hold the output |
| **Invert pattern** | Swaps ones and zeros |
| **Start delay** | Sends the pattern later |
| **Driving** | Untick to switch the output off |

Use **other** for an aggressor and **quiet low** or **quiet high** for a victim when you study crosstalk.

## Know the limits of an ideal driver

An ideal driver has straight edges and one fixed resistance. It does not include package parasitics, clamp diodes, current limits or supply noise. Use an IBIS model when those affect your result.
