This tutorial starts in **Board mode**. On a routed design, FYSA takes the line from the copper and stackup. You tell it which pins drive, which pins receive, and how strong each driver is. The example uses the SPI signals of a four-layer KiCad board.

## Open the demo board

1. On the FYSA start page, choose **Try an example board… > Demo board**. If using the downloaded ZIP, extract it, choose **Open Design…** and select **Demo_Board.kicad_pcb**.
2. On **Board**, click the end of the **SPI_MOSI** trace at U1. You can also type the name in **Signals** and select it there.

## Check the driver and receiver pins

Look at **Selection** in the side panel. It shows the net, then the selected pin. U1.2 should read **driver**. Purple triangles mark drivers on the board and yellow triangles mark receivers.

![SPI_MOSI is selected. The buttons under the pin set it as a driver or a receiver.](board-pin.png "0.4 62.9 18.6 17.3")

On your own design, select a pin and click **Driver** or **Receiver** to mark it.

## Check the driver strength

With U1.2 selected, click **Driver**. FYSA opens **Simulation > Drivers and receivers** at this pin. The values for this driver are saved with the demo board, so they are already filled in.

- **Driver model** is **Default, with own R or C**.
- **Resistance** is **18**. This is the output resistance of the driver in ohms, in series with its output.
- **Edge** shows **0.4 (from U1)**. This edge is set for the whole part, on the **Parts and power** page.

![Drivers and receivers opens at the selected pin. The driver is above and its receiver is below.](board-driver-page.png "5.1 11.6 9.3 3.4,54.9 19.7 43.1 34.8,54.9 54.9 43.1 39.3")

![The 18 Ω output resistance of U1.2 is in Resistance, below Driver model.](board-driver-model.png "22.2 48.9 75.6 9.8,22.2 59.3 75.6 9.2")

On your own design, choose the **Driver model** that matches your data:

- With an IBIS file from the manufacturer, choose **IBIS file**.
- With levels, resistance and edges from a data sheet, choose **My own values**.
- With only the output resistance, leave **Default** and type it in **Resistance**.

See [Set board drivers and receivers](../../guide/board-signals/) for each choice. Leave the values unchanged here.

## Check the SPI signals

Open **Signal Integrity** and click **Check signal integrity**. Select **SPI_MOSI**. It should show an overshoot of **21.2%** and a suggested series resistor of **33 Ω**.

![The rising edge is on the left and the eye at the clock rate is on the right. The dashed trace includes the suggested resistor.](board-si.png "0.4 11.2 9.4 3.7")

This eye uses a PRBS7 pattern at the clock rate set for the board. To choose another frequency or pattern for this net alone, set its [**Pattern** and frequency](../../guide/board-signals/index.html#set-the-frequency-and-pattern) on **Drivers and receivers** or use an SI Lab copy as below.

## Copy the signal to SI Lab

The rest of this tutorial uses **SI Lab**.

1. Return to **Board** and select **SPI_MOSI**.
2. Choose **Signals > Open in SI Lab…** (**Ctrl+Shift+W**). Leave **Include** at **Whole circuit** and **Also include strongest aggressors** at **None**. Untick **Model surface pads** if it is ticked, so that the trace stays in one piece.
3. Click **Review circuit**. It should list one driver, **U1_2**, and one receiver, **U2_4**. Click **Open in SI Lab**.
4. Check the new window. The driver has the 18 Ω and 400 ps from the board. The trace is now one line of **50.1 Ω** and **178 ps**.

![Review circuit lists what FYSA will copy before it opens the new window.](extract-review.png)

![The routed signal is now a circuit that you can edit. The board design does not change.](routed-link.png)

In **Table**, the overshoot is **1119.4 mV**. This is larger than on **Signal Integrity**, because **Signal Integrity** limits it with an estimated clamp diode. The ideal SI Lab receiver has no clamp.

## Add a series resistor

1. Click **Compare** to keep the present result as **A**.
2. Open **Blocks** and drag **Resistor** onto the wire next to U1_2. Release it when the wire is highlighted.
3. Set it to **33 Ω**.

![The routed signal is on the left and the version with 33 Ω is on the right.](routed-wave.png "compare|routed-33r.png|As routed|33 Ω|50")

The demo board already has a 33 Ω resistor on **SPI_SCK**. Open that net in SI Lab in the same way to compare the two.

## Check your results

| Signal | Overshoot | Flight time |
| --- | ---: | ---: |
| SPI_MOSI as routed | 1119.4 mV | 415 ps |
| SPI_MOSI with 33 Ω | 1.1 mV | 494 ps |
| SPI_SCK, 33 Ω on the board | 1.5 mV | 481 ps |

The resistor removes the overshoot, but it slows the edge at the receiver. The signal therefore takes longer to reach the threshold.

You can now set a [PRBS or bit pattern](../../guide/stimulus/) and read an eye for the routed signal. Any change you decide to keep must also be made in your schematic and layout.
