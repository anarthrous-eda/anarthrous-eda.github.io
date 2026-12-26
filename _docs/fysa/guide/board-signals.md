On a routed design, the copper and stackup describe the line. You set which pins drive and receive, and the model or strength of each part. For patterns, PRBS eyes and corner runs, send the signal to What-if.

## Set pin roles

1. On **Board**, click the trace or pad at the pin. **Selection** shows the net and the pin.
2. Click **Driver** or **Receiver** under the pin. **Clear** returns it to the role that FYSA found from the design.
3. Check the markers on the board. Drivers are purple and receivers are yellow.

![Selection shows the net, its routed length and the role of the selected pin.](board-pin.png "0.4 71.0 19.7 14.2")

## Set the models

Open **Simulation > Models**.

- In **Parts**, add the part and choose an IBIS file, or enter its **Edge**.
- In **Pin overrides**, enter a pin such as `U1.2` to set its resistance, capacitance, role or edge.

![Parts applies to every pin of a component. Pin overrides applies to one pin.](board-models.png "2.1 20.9 95.9 40.5,2.1 72.5 95.9 15.2")

Pins without a model use the values on **Simulation > Settings**. The defaults are a 3.3 V swing, a **40 Ω** driver, a **1 ns** edge and a **5 pF** receiver.

## Compare the two modes

| Task | Board | What-if |
| --- | --- | --- |
| Ideal driver | Swing, resistance and edge | Levels or swing, common mode, resistance, rise and fall |
| IBIS model | Linear version of the buffer | Linear (**Live**) or full tables (**Accurate**) |
| Signal at the receiver | **SI** tab, one edge | Any stimulus, at any probe |
| Eye diagram | **SI** at the clock rate. **Channels** for a PRBS, mainly on differential pairs | Any PRBS, clock or pattern |
| Your own bit pattern | Not available | **pattern** stimulus |
| Model corners and sweeps | Not available on these tabs | Toolbar |

## Check many signals at once

Open **SI** and click **Check signal integrity**. The table lists each net with its impedance, delay and overshoot, worst first. Select a row to see its edge and eye.

![The suggested series resistor and the result with it are in the table and the dashed trace.](board-si.png "0.4 11.2 10.0 3.7")

This tab estimates the clamp diodes of an unmodelled receiver, so its overshoot can be lower than the same signal in What-if.

## Send a signal to What-if

1. Select the net on **Board** or in **Signals**.
2. Choose **Signals > Send to What-if…** (**Ctrl+Shift+W**).
3. For one leg of a pair, choose **Yes** to send both legs. For a single net, choose **Yes** to include its three strongest aggressors or **No** to send it alone.

![The routed line, its driver and its receiver become blocks. Edits here do not change the board.](routed-link.png)

FYSA works out the line from the routing with its field solver. Vias, stubs and passive parts on the net are included, and assigned IBIS models come with it. See [the routed signal tutorial](../../tutorials/routed-signal/) for a complete example.
