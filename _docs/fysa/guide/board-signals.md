In **Board mode**, a driver or receiver is a pin of a part on your design. You mark the pin on **Board** or choose it from a list, and set its values on **Simulation > Drivers and receivers**. To add a driver to a drawn link, see [Drivers](../drivers/) in SI Lab.

## Set up drivers and receivers in one place

**Simulation > Drivers and receivers** lists every signal with its driver, its receivers and the values that FYSA uses.

1. Click the **Simulation** tab at the top of the window, then the **Drivers and receivers** page.
2. Select a signal. To shorten the list, type in the filter or tick **Set up only**.
3. Under **Driver**, check **Driving pin**. The list shows **(assumed)** where FYSA chose the pin itself.
4. Set the [pattern and frequency](#set-the-frequency-and-pattern) if this driver differs from the rest of the board.
5. Choose the [**Driver model**](#choose-how-to-describe-a-driver). The page shows only the fields that apply to it.
6. Under **Receivers**, give each receiver an IBIS file, or type its resistance and capacitance to ground. **Simulated as** shows the load that FYSA uses.

![SPI_SCK is set up as a 25 MHz clock with typed levels and edges. The other signals run at the clock frequency of the board settings.](board-drivers.png "5.1 11.6 9.3 3.4,1.5 46.5 40.6 3.4,54.9 19.7 42.3 45.8")

Click **Show on board** beside **Driving pin**, or below the receivers, to see that pin on **Board**.

## Set the frequency and pattern

By default every driver uses **Clock frequency** and **Activity** from **Simulation > Settings**. To run signals at different speeds together, set **Pattern** and the frequency for each driver. They work with an IBIS model and with an ideal driver.

| **Pattern** | Enter | Eye on **Signal Integrity** | Aggressor on **Noise** |
| --- | --- | --- | --- |
| **As in the settings** | **Frequency**, or leave it blank to use the settings | PRBS7, one bit per clock cycle | The **Activity** setting |
| **Clock** | **Frequency** | The clock itself | A continuous clock |
| **Random data** | **Data rate** | PRBS7 at that rate | Random data at that rate |

Aggressors at different frequencies have no fixed timing between them. **Noise** adds their peaks, which is the worst case when their edges line up. Aggressors at the same frequency switch together.

If the edges are too slow for the frequency, the driver never reaches its levels. FYSA shows a warning. Correct the values before you use the result.

## Set pin roles

1. On **Board**, click a pad. **Selection** shows the net and the pin.
2. Click **Driver** or **Receiver** under the pin. FYSA marks the pin and opens **Drivers and receivers** at its signal.
3. Click **Show on board** to return, and check the markers. Drivers are purple and receivers are yellow.

![Selection shows the net, its routed length and the role of the selected pin.](board-pin.png "0.4 62.9 18.6 17.3")

To remove a role, select the pin on **Board** and click **Clear** beside **Receiver**.

Each net needs one driver and at least one receiver. If you mark a second pin as the driver, FYSA removes the mark from the first. For a bus that works in both directions, run it once with each end as the driver.

## Choose how to describe a driver

Set **Driver model** on **Drivers and receivers** to match the data you have.

| You have | **Driver model** |
| --- | --- |
| Nothing yet | **Default**, which uses the values for the whole board |
| Only the output resistance, capacitance or edge time | **Default**, then [type the values that you know](#set-a-resistance-capacitance-or-edge) |
| A manufacturer’s IBIS file | [**IBIS file**](#use-an-ibis-model) |
| Levels, resistance and edge times from a data sheet | [**My own values**](#set-up-an-ideal-driver) |

When you choose another model, FYSA keeps the values of the last one. They return if you choose it again.

## Set up an ideal driver

**My own values** describes one driver, or both legs of a pair, with the same values as an ideal driver in SI Lab.

1. On **Drivers and receivers**, select the signal and check **Driving pin**.
2. Set **Driver model** to **My own values**. The fields start with the values that FYSA was already using.
3. Enter the **Low level**, **High level**, **Resistance**, **Rise time** and **Fall time**.

For a pair, select either leg. **Differential** is ticked when FYSA recognises the pair and both legs are on the same part. Enter the **Open-circuit swing**, **Common mode** and the delay of N in **N after P**. The resistance is for each leg.

![Both legs of this LVDS driver share one set of values. The swing is quoted with no load.](board-driver-pair.png "54.9 19.7 42.3 49.3")

These values replace the IBIS model, edge and voltage settings for that driver. They also replace the edge and swing of an interface profile. Choose **Default** or **IBIS file** to return to them. **Pattern** and the frequency are separate and apply with every driver model. **Signal Integrity** checks each leg of a pair as a separate signal. **All pairs**, under **Interfaces**, and **Noise** use all of the values except the common mode, which does not change their results.

## Use an IBIS model

1. On **Drivers and receivers**, select the signal and check **Driving pin**.
2. Set **Driver model** to **IBIS file**. If the part has no file yet, choose the manufacturer’s file. If it contains several components, select the one that matches the part.
3. If the file offers several models for the pin, choose one in **IBIS model**.
4. Leave **Edge** blank to use the edge from the IBIS file.

For a receiver, select its row under **Receivers** and click **IBIS file for selected…**.

An IBIS file belongs to its part, so FYSA also uses it for the other pins of that part. To leave one pin out, set its **Driver model** to **Default**, or set the **IBIS model** of a receiver to **Not used**. To take the file away from the whole part, use [**Parts and power**](#set-values-for-a-whole-part).

Board mode first uses a linear version of each buffer. To use the full IBIS tables, select the net on **Signal Integrity** and click [**Run Accurate**](../board-run/index.html#use-the-full-ibis-tables).

## Set a resistance, capacitance or edge

You can change one value of a driver and leave the rest at the defaults.

1. On **Drivers and receivers**, select the signal and set **Driver model** to **Default**.
2. Enter the output resistance in **Resistance**, the capacitance at the pin in **C to ground** or the 10–90% edge in **Edge**. Leave a field blank to use the value shown in grey.
3. Read **Simulated as**, below the fields, to check the result.

If you type a resistance or a capacitance, **Driver model** changes to **Default, with own R or C**.

![U1.2 has an output resistance of 18 Ω. Its edge comes from the part, U1.](board-driver-model.png "22.2 48.9 75.6 9.8,22.2 59.3 75.6 9.2")

For a receiver, type **R to ground** and **C to ground** in its row. They replace its IBIS model.

## Set values for a whole part

**Simulation > Parts and power** holds the values that apply to every pin of a part. To add one, type its designator under **Parts**, such as `U1`, and click **Add part**.

![Parts has one row for each component. U1 has an edge of 0.4 ns.](board-parts.png "19.1 11.6 7.7 3.4,2.2 19.7 95.7 45.6")

| Column | Enter |
| --- | --- |
| **IBIS file** | The manufacturer’s model for the part. It is the same file as on **Drivers and receivers** |
| **IBIS component** | The name of the part inside that file |
| **Edge** | The 10–90% edge of its outputs, in ns |

Leave a cell blank to use the next source of data. **PSRR**, **EMIRR**, **Regulator** and **Power distribution** affect the **Noise** results. You do not need them for an edge or an eye.

If the project holds values for pins on no signal, such as supply pins, the page also lists them under **Values of pins on no signal**. FYSA does not simulate them.

## Order of the values

FYSA uses the most specific value that you enter.

| Scope | Where | Values |
| --- | --- | --- |
| One driver or pair | **Drivers and receivers**, under **Driver** | Pattern, frequency, driver model, levels or swing, common mode, resistance, capacitance and edges |
| One receiver | **Drivers and receivers**, under **Receivers** | IBIS model, resistance and capacitance to ground |
| One part | **Parts and power**, under **Parts** | IBIS file and edge |
| Whole board | **Simulation > Settings** | Clock frequency, activity, swing, driver resistance, edge and receiver capacitance |

The defaults for the whole board are a **3.3 V** swing, a **40 Ω** driver, a **1 ns** edge and a **5 pF** receiver.

Next, [run the board](../board-run/).
