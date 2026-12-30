In **Board mode**, a driver or receiver is a pin of a part on your design. You set the role of the pin and the electrical data of the part. To add a driver to a drawn link, see [Drivers](../drivers/) in SI Lab.

## Set up drivers and receivers in one place

**Simulation > Drivers and receivers** lists every signal with its driver, its receivers and the values that FYSA uses. You can set up each signal here without the **Board** tab.

1. Click the **Simulation** tab at the top of the window, then the **Drivers and receivers** page.
2. Select a signal. To shorten the list, type in the filter or tick **Set up only**.
3. Under **Driver**, check **Driving pin**. The list shows **(assumed)** where FYSA chose the pin itself.
4. For an IBIS buffer, click **IBIS file…**. If the file offers several models for the pin, choose one in **IBIS model**. Without an IBIS file, tick **Set up this driver** and enter the levels, resistance and edges from the data sheet.
5. Set the [pattern and frequency](#set-the-frequency-and-pattern) if this driver differs from the rest of the board.
6. Under **Receivers**, give each receiver an IBIS file, or type its resistance and capacitance to ground. **Simulated as** shows the load that FYSA uses.

![SPI_SCK is set up as a 25 MHz clock with typed levels and edges. The other signals run at the clock frequency of the board settings.](board-drivers.png "5.1 11.4 9.4 3.8,1.4 46.3 40.8 3.9,54.7 19.7 42.6 45.4")

An IBIS file belongs to its part, so FYSA also uses it for the other pins of that part.

The sections below give the same values from the **Board** tab, where you click the pad, and from the **Models** page, where you type the pin.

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
2. Click **Driver** or **Receiver** under the pin. Use **Clear** beside them to remove your choice.
3. Check the markers. Drivers are purple and receivers are yellow.

![Selection shows the net, its routed length and the role of the selected pin.](board-pin.png "0.4 66.2 18.6 13.9")

Each net needs one driver and at least one receiver. For a bus that works in both directions, run it once with each end as the driver.

## Choose how to describe a driver

| You have | Use |
| --- | --- |
| A manufacturer’s IBIS file | [An IBIS model](#use-an-ibis-model) on **Drivers and receivers** or **Models** |
| Levels, resistance and edge times from a data sheet | [**Driver setup**](#set-up-an-ideal-driver) on **Board** or **Drivers and receivers** |
| One edge time for a whole part | **Parts** on the **Models** page |
| Nothing yet | The defaults for the whole board |

## Set up an ideal driver

**Driver setup** describes one driver, or both legs of a pair, with the same values as an ideal driver in SI Lab.

1. On **Board**, click the driver’s pad. You can also select a signal that already has a driver.
2. In the side panel, open **Driver setup** and tick **Set up this driver**. The fields start with the values that FYSA was already using.
3. Enter the **Low level**, **High level**, **Resistance**, **Rise time** and **Fall time**.

![Driver setup is below Selection. It applies to the pin named at the top, here U1.2.](board-driver.png "0.4 57.2 18.6 37.0")

For a pair, click either leg. **Differential** is ticked when FYSA recognises the pair and both legs are on the same part. Enter the **Open-circuit swing**, **Common mode** and the delay of N in **N after P**. The resistance is for each leg.

![Both legs of this LVDS driver share one setup. The swing is quoted with no load.](board-driver-pair.png "0.4 57.2 18.6 41.0")

A driver setup replaces the IBIS model, edge and voltage settings for that driver. It also replaces the edge and swing of an interface profile. Untick **Set up this driver** to return to them. **Pattern** and the frequency are separate and apply with or without a driver setup. **Signal Integrity** checks each leg of a pair as a separate signal. **All pairs**, under **Interfaces**, and **Noise** use the whole setup except the common mode, which does not change their results.

## Open the Models page

Click the **Simulation** tab at the top of the window, then the **Models** page. This page holds the electrical data for your parts and pins.

![Simulation is in the Setup group of tabs. Parts applies to every pin of a component. Pin overrides applies to one pin.](board-models.png "23.6 6.2 6.9 3.9,19.1 11.4 4.5 3.8,1.9 19.3 96.1 30.1,1.9 57.7 96.1 11.3")

| Table | Column | Enter |
| --- | --- | --- |
| **Parts** | **IBIS file** | The manufacturer’s model for the part |
| **Parts** | **IBIS component** | The name of the part inside that file |
| **Parts** | **Edge** | The 10–90% edge of its outputs, in ns |
| **Pin overrides** | **Resistance** | Series output resistance of a driver, or load resistance of a receiver to ground |
| **Pin overrides** | **C to ground** | Capacitance at the pin, in pF |
| **Pin overrides** | **Role** | What the pin does when you enter a resistance or capacitance |
| **Pin overrides** | **Edge** | The 10–90% edge of this output, in ns |

Leave a cell blank to use the next source of data. **PSRR**, **EMIRR**, **Regulator** and **Power distribution** affect the **Noise** results. You do not need them for an edge or an eye.

## Use an IBIS model

1. On **Simulation > Models**, type the designator under **Parts**, such as `U1`, and click **Add part**.
2. Select its row and click **IBIS file for selected…**. Choose the manufacturer’s file.
3. Check **IBIS component**. Enter a name if the file contains more than one component. FYSA cannot use the file without it.
4. Leave **Edge** blank to use the edge from the IBIS file.

A resistance or capacitance in **Pin overrides** replaces the IBIS model for that pin. So does a **Driver setup**. Leave them blank to keep the model.

Board mode first uses a linear version of each buffer. To use the full IBIS tables, select the net on **Signal Integrity** and click [**Run Accurate**](../board-run/index.html#use-the-full-ibis-tables).

## Set a resistance or edge on the Models page

Use this page to enter values for many pins, or for a receiver.

1. On **Simulation > Models**, type the pin under **Pin overrides**, such as `U1.2`, and click **Add pin**.
2. Enter the output resistance in **Resistance**. Set **Role** to **driver**.
3. Enter the edge time in **Edge**. To use one edge for every output of the part, enter it under **Parts** instead.
4. Open **Simulation > Settings** to set the **Signal swing**. It applies to the whole board.

FYSA uses the most specific value that you enter.

| Scope | Where | Values |
| --- | --- | --- |
| One driver or pair | **Driver setup** on **Board** or **Drivers and receivers** | Pattern, frequency, levels or swing, common mode, resistance, rise and fall |
| One pin | **Simulation > Models > Pin overrides** | Resistance, capacitance, role and edge |
| One part | **Simulation > Models > Parts** | IBIS file and edge |
| Whole board | **Simulation > Settings** | Clock frequency, activity, swing, driver resistance, edge and receiver capacitance |

The defaults for the whole board are a **3.3 V** swing, a **40 Ω** driver, a **1 ns** edge and a **5 pF** receiver.

Next, [run the board](../board-run/).
