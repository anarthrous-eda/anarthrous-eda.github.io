In **Board mode**, a driver or receiver is a pin of a part on your design. You set the role of the pin and the electrical data of the part. To add a driver to a drawn link, see [Drivers](../drivers/) in What-if mode.

## Set pin roles

1. On **Board**, click a pad. **Selection** shows the net and the pin.
2. Click **Driver** or **Receiver** under the pin. Use **Clear** beside them to remove your choice.
3. Check the markers. Drivers are purple and receivers are yellow.

![Selection shows the net, its routed length and the role of the selected pin.](board-pin.png "0.4 71.0 19.7 14.2")

Each net needs one driver and at least one receiver. For a bus that works in both directions, run it once with each end as the driver.

## Choose how to describe a driver

| You have | Use |
| --- | --- |
| A manufacturer’s IBIS file | [An IBIS model](#use-an-ibis-model) on the **Models** page |
| Levels, resistance and edge times from a data sheet | [**Driver setup**](#set-up-an-ideal-driver) on **Board** |
| One edge time for a whole part | **Parts** on the **Models** page |
| Nothing yet | The defaults for the whole board |

## Set up an ideal driver

**Driver setup** describes one driver, or both legs of a pair, with the same values as an ideal driver in What-if mode.

1. On **Board**, click the driver’s pad. You can also select a signal that already has a driver.
2. In the side panel, open **Driver setup** and tick **Set up this driver**. The fields start with the values that FYSA was already using.
3. Enter the **Low level**, **High level**, **Resistance**, **Rise time** and **Fall time**.

![Driver setup is below Selection. It applies to the pin named at the top, here U1.2.](board-driver.png "0.4 65.4 19.7 28.6")

For a pair, click either leg. **Differential** is ticked when FYSA recognises the pair and both legs are on the same part. Enter the **Open-circuit swing**, **Common mode** and the delay of N in **N after P**. The resistance is for each leg.

![Both legs of this LVDS driver share one setup. The swing is quoted with no load.](board-driver-pair.png "0.4 65.4 19.7 31.8")

A driver setup replaces the IBIS model, edge and board settings for that driver. It also replaces the edge and swing of an interface profile. Untick **Set up this driver** to return to them. **SI** checks each leg of a pair as a separate signal. **Channels** and **Noise** use the whole setup except the common mode, which does not change their results.

## Open the Models page

Click the **Simulation** tab at the top of the window, then the **Models** page beside **Signals** and **Settings**. This page holds the electrical data for your parts and pins.

![Simulation is in the Setup group of tabs. Parts applies to every pin of a component. Pin overrides applies to one pin.](board-models.png "23.4 3.2 7.2 5.2,10.3 10.4 5 5,2.1 20.9 95.9 40.5,2.1 72.5 95.9 15.2")

| Table | Column | Enter |
| --- | --- | --- |
| **Parts** | **IBIS file** | The manufacturer’s model for the part |
| **Parts** | **IBIS component** | The name of the part inside that file |
| **Parts** | **Edge** | The 10–90% edge of its outputs, in ns |
| **Pin overrides** | **R to ground** | Output resistance of a driver, or load resistance of a receiver |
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

Board mode first uses a linear version of each buffer. To use the full IBIS tables, select the net on **SI** and click [**Run Accurate**](../board-run/index.html#use-the-full-ibis-tables).

## Set a resistance or edge on the Models page

Use this page to enter values for many pins, or for a receiver.

1. On **Simulation > Models**, type the pin under **Pin overrides**, such as `U1.2`, and click **Add pin**.
2. Enter the output resistance in **R to ground**. Set **Role** to **driver**.
3. Enter the edge time in **Edge**. To use one edge for every output of the part, enter it under **Parts** instead.
4. Open **Simulation > Settings** to set the **Signal swing**. It applies to the whole board.

FYSA uses the most specific value that you enter.

| Scope | Where | Values |
| --- | --- | --- |
| One driver or pair | **Board > Driver setup** | Levels or swing, common mode, resistance, rise and fall |
| One pin | **Simulation > Models > Pin overrides** | Resistance, capacitance, role and edge |
| One part | **Simulation > Models > Parts** | IBIS file and edge |
| Whole board | **Simulation > Settings** | Swing, driver resistance, edge and receiver capacitance |

The defaults for the whole board are a **3.3 V** swing, a **40 Ω** driver, a **1 ns** edge and a **5 pF** receiver.

Next, [run the board](../board-run/).
