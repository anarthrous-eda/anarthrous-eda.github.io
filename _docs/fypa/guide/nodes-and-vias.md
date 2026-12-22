Start at a load that misses its limit. Follow the current back to the source, one conductor at a time. Keep a record of the terminal names, the reference and the units in each column.

## Read a pin row

**Nodes** lists individual terminal pads. Filter by role when you want all the sinks. For a complete loop, return to **All roles** and **All rails**, then check that Global Focus is off. A row number can move when you sort. Use the full pad label in any calculation.

![The four rows on this board cover both terminals of U1 and both terminals of U2.](pins.png "5 19 31 74,74 19 25 74")

In the 1 A KiCad example, **Voltage** at U2-1 is about **4.98496 V**. Its **Drop** is about **−0.01504 V**. The sign shows the change relative to the rail reference. The GND return row at U2 can have zero in **Drop** even with a non-zero voltage. Use **Voltage** on both pads when reconstructing a differential reading.

| Measurement | Calculation | Loss |
| --- | --- | ---: |
| Feed | U1-1 minus U2-1 | 15.04 mV |
| Return | U2-2 minus U1-2 | 2.70 mV |
| Complete path | Feed plus return | 17.74 mV |

Sort by **Margin** ascending to find pins closest to their limits. Inspect **Min V**, **Max V** and any supply tolerance before interpreting a status. For a shared supply pad group, keep the individual rows until you know which one limits the part.

## Find the vertical loss

In **Vias**, clear **Show only warnings**. Filter to `GND` and sort by **X**. Verify the layer span and hole type before reading the current. A through connection may span more layers than the segment carrying its highest current.

![Read the potentials in volts and the barrel difference in millivolts. The last column gives dissipated power.](barrels.png "0 7 34 87,35 7 15 87,68 7 31 87")

For the via at **X = 120 mm**, the top is about **2.70 mV** and the bottom **1.82 mV**. The magnitude of the difference is about **0.88 mV**. At 1 A that amounts to **0.88 mW** in the barrel. The other via has the opposite voltage direction and positive dissipation too.

A warning threshold is a screening value. Check the actual hole, wall thickness, span and cooling of the highest-current via before deciding on a change. Two adjacent vias may share unequally.

## Reconcile the power

On this simple, single-load circuit, **1 A × 17.74 mV ≈ 17.74 mW** for the loop. The **Copper I²R loss** in the scenario summary is about **15.98 mW** for the sheets. The two barrels add about **1.76 mW**. The small remainder depends on rounding.

![With less plating, the sheet loss stays close to the base value even though ground rises at the load.](what-thin.png "1 52 97 11,1 86 97 11")

Use this check to catch missing return contributions. For several loads or a converter, start from the power entering and leaving each branch. Multiplying the total board current by the worst pin drop would assign that worst path to every load.
