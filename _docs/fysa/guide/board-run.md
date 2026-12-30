A **Board mode** run checks many signals at once. Read single-ended signals on **Signal Integrity** and differential pairs, buses and links on **Interfaces**.

## Run the analyses

Press **Run** at the right of the tabs. FYSA runs **Impedance**, **Coupling**, **Board check**, **Noise**, **Signal Integrity** and **Interfaces** in turn, and skips any that are up to date. The button turns grey when all the results are current.

Each results tab also has its own button. Use **Check signal integrity** on **Signal Integrity** or **Check interfaces** on **Interfaces** to run only that tab. For **Impedance**, see [Plot impedance along a route](../../tutorials/impedance-along-route/). For **Board check**, see [Check the layout against geometry rules](../board-check/). For **I2C**, see [Test an I2C bus](../../tutorials/i2c-bus/).

## Read an edge and its reflections

Open **Signal Integrity** and select a net. The left plot shows the rising edge at each receiver.

![The table lists the nets with the largest overshoot first. The plots show the selected net.](board-si.png "0.4 11.2 9.4 3.7,1.2 29.5 97.6 20.8")

| Column | Meaning |
| --- | --- |
| **Z0** | Impedance of the routed line |
| **Delay** | Time from the driver to the receiver |
| **Overshoot** | Voltage above the settled level, as a percentage of the swing |
| **Monotonic** | **yes** if the edge rises without a dip |
| **Series R** | Suggested resistor at the driver |
| **Overshoot with R** | Result with that resistor, shown as a dashed trace |

If a net is missing, check that it is tagged as an aggressor. You can also type its name in **Nets** at the top of the tab.

FYSA estimates the clamp diodes of a receiver that has no model. This can limit the overshoot on **Signal Integrity** to one diode drop above the supply.

## Check an interface against its own limits

**Interfaces** has a page for each kind of interface that FYSA finds from the net names. **Check interfaces** runs every page shown.

![The SPI page for the Demo Board. The checks give the time left at the clock chosen, and the overshoot of each line.](interfaces-spi.png "1.9 36.6 61.0 4.1,1.9 62.4 63.6 22.8")

| Page | What it checks |
| --- | --- |
| **I2C** | Rise time, levels and pull-ups at 100 kHz, 400 kHz and 1 MHz |
| **SPI** | Flight time and overshoot of each line, setup and hold at each clock, and the highest clock |
| **SD/eMMC** | The same in each speed mode, and the pull-ups |
| **DDR** | Skew, setup and hold margins and eyes of each byte lane, and of the address nets at each memory |
| **PCIe** | Loss, return loss, skew, impedance and AC coupling capacitors of each lane, and the highest generation the routing supports |
| **USB** | Loss, skew and impedance for USB 2.0 and USB 3.2, the USB 2.0 eye, protection parts and AC coupling capacitors |
| **LVDS** | Skew to the clock pair, termination, impedance and eye |
| **MIPI** | Skew of each D-PHY data lane to the clock lane, and the highest rate |
| **All pairs** | Every differential pair by itself, with its loss and [PRBS eye](#read-a-prbs-eye-for-a-differential-pair) |

FYSA assigns each net its role from its name. Check the roles on **Nets** for DDR, **Lanes** for PCIe, **Lines** for SPI and SD/eMMC, and **Pairs** for USB, LVDS and MIPI. Double-click one to correct it. Enter what the board does not contain on **Setup**, such as the memory speed or this board’s share of the PCIe loss budget.

An SPI or SD/eMMC result also depends on the timing of the parts. Open **Parts** and enter the setup, hold and output delay from each datasheet. Until then, those checks are **not checked** and show the time left for the parts. SD and eMMC devices use the published times of each speed mode, so only the host needs figures.

If a page is missing, select **Show interfaces not found**.

The results are guidance and not a compliance test. **Notes** on each page lists the assumptions.

## Use the full IBIS tables

The check above uses a linear version of each buffer, so that it can run many nets quickly. **Run Accurate** runs the nets you choose again with the full IBIS curves, clamps and switching waveforms. Use it for the final result on a net with IBIS models, and for any net that the first check flags.

1. Click **Check signal integrity**.
2. Select one or more nets in the table. Hold **Ctrl** or **Shift** to select several.
3. Under the table, keep **Selected nets**, or choose **Flagged nets** to run every net that the first check flagged.
4. Set **IBIS corner** to **Typical**, **Slow** or **Fast**. Use **Fast** to check overshoot.
5. Click **Run Accurate**. Allow several seconds for each net.

![Run Accurate is under the table. The Overshoot column keeps the linear result, and the Accurate columns are beside it.](board-accurate.png "7.0 50.1 23.7 4.0,28.1 30.1 7.9 9.3,42.6 30.1 21.2 9.3")

Both edges appear on the left plot. The eye on the right is the Accurate one. The Accurate result decides whether the net is flagged. The first check always uses the typical corner, so a **Fast** or **Slow** result also includes the change of corner.

In this example, SPI_MOSI has a strong IBIS driver. Its overshoot is **27.8%** in the first check and **37.0%** with the full tables at the fast corner.

**Accurate overshoot** is the worse of the rising and falling edges. Point at an Accurate value to see what the run assumed.

At least one pin on the net needs an [IBIS model](../board-signals/). Without one the result would not change, so FYSA skips the net and says so beside **Check signal integrity**. **All pairs** and **Noise** always use linear buffers.

## Read an eye for a single-ended signal

The right plot on **Signal Integrity** is an eye with a PRBS7 pattern. Each bit lasts one clock cycle, so the default **50 MHz** clock gives 50 Mb/s. Set **Clock frequency** on **Simulation > Settings**. A driver with its own [frequency and pattern](../board-signals/index.html#set-the-frequency-and-pattern) uses those instead. The title of the plot then gives the rate.

For a driver set to **Clock**, the plot shows the high and low halves of the clock over each other. **Eye mask** above the plot tests the opening of a data signal against an [eye mask](../eye-masks/). It does not apply to a clock.

## Read a PRBS eye for a differential pair

Open **Interfaces > All pairs** and select a pair. The eye uses a PRBS and the plot beside it shows the loss.

![The eye is on the left and the loss is on the right. The lines underneath give each check with its value and limit.](board-channels.png "1.8 36.6 96.4 4.1,1.4 55.8 48.6 33.4,1.4 90.2 97.2 7.6")

A pair whose net class matches an interface profile, such as LVDS, runs at the data rate, edge and swing of that profile. FYSA gives it a **pass**, **warning** or **fail**. The limits are a guide for a first check and are not the compliance limits of the standard. The pair in this example has a **warning**, because its impedance reaches **113 Ω** where the legs spread apart at the ends. The guide range is 100 Ω ± 10%.

A pair that another page checks, such as a PCIe lane, shows the verdict of that page once it has run.

A pair without a profile uses **Data rate** and **PRBS order** from **Simulation > Settings**, under **Channel**. The choices are PRBS7, 9, 11 and 15. The same group sets the transmitter swing, impedance and edge. The pair fails only if the eye is closed.

A pair whose driver is set to [**My own values**](../board-signals/index.html#set-up-an-ideal-driver) uses the swing, resistance and edges that you entered there. If its **Pattern** is **Random data**, the pair also runs at the data rate of the driver. This replaces the rate of the settings and of a profile. A pair whose driver is set to **Clock** still runs here with a PRBS. Read that clock on **Signal Integrity**.

To see a PRBS eye for a single net, type its name in **Also single-ended** and click **Simulate channels**.

## Allow for jitter and an equaliser

**All pairs** also estimates the eye for random data at a target bit error ratio. The line below the plots gives its height and width. The defaults include no random jitter or receiver noise, so the estimate is optimistic until you enter them.

Open **Simulation > Settings** and find **Channel equalisation and BER**.

| Setting | Use |
| --- | --- |
| **Target BER** | The bit error ratio for the estimate. The default is 1e-12 |
| **Random jitter (rms)**, **Deterministic jitter (pk-pk)** and **Sinusoidal jitter (pk-pk)** | Jitter between the data and the sampling clock |
| **Receiver noise (rms)** | Noise at the receiver’s input |
| **Receive DFE taps** | The decision-feedback equaliser of the receiver. **0** leaves it out |

## Update the results

A change to a model, tag or setting marks the affected results as out of date. Press **Run** again. If you change the layout, save it in your PCB editor and choose **File > Reload Design**.

To test a change on one signal without editing the layout, [open a copy in SI Lab](../board-to-whatif/).
