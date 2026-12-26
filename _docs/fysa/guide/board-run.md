A **Board mode** run checks many signals at once. Read single-ended signals on **SI** and differential pairs on **Channels**.

## Run the analyses

Press **Run** at the right of the tabs. FYSA runs **Impedance**, **Coupling**, **Noise**, **SI** and **Channels** in turn, and skips any that are up to date. The button turns grey when all the results are current.

Each results tab also has its own button. Use **Check signal integrity** on **SI** or **Simulate channels** on **Channels** to run only that tab.

## Read an edge and its reflections

Open **SI** and select a net. The left plot shows the rising edge at each receiver.

![The table lists the nets with the largest overshoot first. The plots show the selected net.](board-si.png "0.4 11.2 10.0 3.7,0.4 32.7 71 15.5")

| Column | Meaning |
| --- | --- |
| **Z0** | Impedance of the routed line |
| **Delay** | Time from the driver to the receiver |
| **Overshoot** | Voltage above the settled level, as a percentage of the swing |
| **Monotonic** | **yes** if the edge rises without a dip |
| **Series R** | Suggested resistor at the driver |
| **Overshoot with R** | Result with that resistor, shown as a dashed trace |

If a net is missing, check that it is tagged as an aggressor. You can also type its name in **Nets** at the top of the tab.

FYSA estimates the clamp diodes of a receiver that has no model. This can limit the overshoot on **SI** to one diode drop above the supply.

## Read an eye for a single-ended signal

The right plot on **SI** is an eye with a PRBS7 pattern. Each bit lasts one clock cycle, so the default **50 MHz** clock gives 50 Mb/s. Set **Clock frequency** on **Simulation > Settings**. You cannot choose another pattern on this tab.

## Read a PRBS eye for a differential pair

Open **Channels** and select a pair. The eye uses a PRBS and the plot beside it shows the loss.

![The eye is on the left and the loss is on the right. The lines underneath give each check with its value and limit.](board-channels.png "0.7 25.6 97.8 5.8,0.4 90 79 9")

A pair whose net class matches an interface profile, such as LVDS, runs at the data rate, edge and swing of that profile. FYSA gives it a **pass**, **warning** or **fail**. The limits are a guide for a first check and are not the compliance limits of the standard.

A pair without a profile uses **Data rate** and **PRBS order** from **Simulation > Settings**, under **Channel**. The choices are PRBS7, 9, 11 and 15. The same group sets the transmitter swing, impedance and edge. The pair fails only if the eye is closed.

To see a PRBS eye for a single net, type its name in **Also single-ended** and click **Simulate channels**.

## Update the results

A change to a model, tag or setting marks the affected results as out of date. Press **Run** again. If you change the layout, save it in your PCB editor and choose **File > Reload Design**.

To test a change on one signal without editing the layout, [send it to What-if](../board-to-whatif/).
