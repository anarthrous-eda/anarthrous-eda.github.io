In **Board mode**, a driver or receiver is a pin of a part on your design. You set the role of the pin and the electrical data of the part. To add a driver to a drawn link, see [Drivers](../drivers/) in What-if mode.

## Set pin roles

1. On **Board**, click a pad. **Selection** shows the net and the pin.
2. Click **Driver** or **Receiver** under the pin. Use **Clear** beside them to remove your choice.
3. Check the markers. Drivers are purple and receivers are yellow.

![Selection shows the net, its routed length and the role of the selected pin.](board-pin.png "0.4 71.0 19.7 14.2")

Each net needs one driver and at least one receiver. For a bus that works in both directions, run it once with each end as the driver.

## Use an IBIS model

1. Open **Simulation > Models**.
2. In **Parts**, enter the designator and click **Add part**.
3. Select the row and click **IBIS file for selected…**. Choose the manufacturer’s file, then check **IBIS component**.

![Parts applies to every pin of a component. Pin overrides applies to one pin.](board-models.png "2.1 20.9 95.9 40.5,2.1 72.5 95.9 15.2")

Board mode uses a linear version of each buffer. For the full IBIS tables, [send the signal to What-if](../board-to-whatif/) and use the **Accurate** engine.

## Describe a driver without IBIS

Set the values that you know. A pin value takes priority over its part, and a part takes priority over the settings for the whole board.

| Scope | Where | Values |
| --- | --- | --- |
| One pin | **Models > Pin overrides** | Resistance, capacitance, role and edge |
| One part | **Models > Parts** | Edge |
| Whole board | **Simulation > Settings** | Swing, driver resistance, edge and receiver capacitance |

The defaults for the whole board are a **3.3 V** swing, a **40 Ω** driver, a **1 ns** edge and a **5 pF** receiver.

Board mode has one edge time for rise and fall. It has no separate high level, low level or common mode for an ideal driver. Use What-if mode when you need them.

Next, [run the board](../board-run/).
