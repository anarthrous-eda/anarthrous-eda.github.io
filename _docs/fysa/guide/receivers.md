In **What-if mode**, a receiver is a block that loads the line and sets the voltages that the results are judged against. Enter thresholds from the data sheet before you rely on a pass or fail. For a pin on a routed design, see [Set board drivers and receivers](../board-signals/).

## Add a receiver

Double-click **Receiver** in **Blocks** and connect it to the far end of the line. Double-click the new block to open its **Properties**. Choose **ideal** or **ibis** for **Model**. For a pair, tick **Differential**. See [IBIS models](../ibis-models/) for the second option.

## Set a single-ended input

| Field | Default | Meaning |
| --- | ---: | --- |
| **Input capacitance** | 2 pF | Capacitance at the pin |
| **Input resistance to ground** | 0 Ω | Load to ground. Zero leaves the input open |
| **Vinh** | 2.0 V | A one must stay above this voltage |
| **Vinl** | 0.8 V | A zero must stay below this voltage |

![The input capacitance loads the line. Vinh and Vinl set the limits for a one and a zero.](receiver-setup.png "17.3 33.4 81.1 7.6,38.1 47.6 60.3 14.7")

The defaults suit a 3.3 V LVTTL input. Change them for 2.5 V, 1.8 V or lower logic.

## Set a differential input

Tick **Differential**. Set **On-die termination across the pair** to the resistance inside the receiver, usually 100 Ω. Enter **0** if the part has none. **Differential threshold** is the smallest difference that the part accepts in either direction.

![The receiver is on the right, with 100 Ω across the pair and a threshold of 0.1 V.](diff-ends.png "52.1 50.1 45.5 15.5")

## Check the input voltage limits

A data sheet also limits how far the input may go above its supply or below ground. FYSA can check each pin against those limits.

1. Double-click the receiver and find **Input voltage limits**.
2. Enter **VIN max**, **VIN min** or both. A blank field turns that limit off.
3. Enter the time that the data sheet allows in **Allowed excursion**. With **0**, any excursion fails.

![The input passes 3.6 V and −0.3 V for longer than the 250 ps allowed, so the badge reads FAIL · VIN.](vin-limits.png "73.5 44.9 25.1 18.3")

Red dashed lines mark the limits on the plot when you show the receiver’s input pin. The check applies to each single excursion, and to the voltage of each leg to ground on a pair. It tests the simulated waveform against the values that you enter. It does not predict damage to the part.

## Add external termination

Place a termination where it is fitted on the board. Compare its value with the line impedance.

| Type | Blocks | Use |
| --- | --- | --- |
| Series | **Resistor** beside the driver | One receiver at the end of the line. Driver plus resistor should match the line |
| Parallel | **Termination** at the receiver | Draws current continuously. Lowers the received level |
| Across a pair | **On-die termination** or a resistor across the pair | LVDS and similar links |

See [the first tutorial](../../tutorials/first-simulation/) for a series resistor and [the differential tutorial](../../tutorials/differential-eye/) for the effect of a missing termination.

## Know the limits of an ideal receiver

An ideal receiver has no clamp diodes, so overshoot at its pin can be larger than on a real part. Use the overshoot to find a problem. Use an IBIS model with the **Accurate** engine to include the clamps.
