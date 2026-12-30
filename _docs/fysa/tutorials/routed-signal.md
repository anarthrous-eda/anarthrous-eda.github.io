This tutorial starts in **Board mode**. On a routed design, FYSA takes the line from the copper and stackup. You tell it which pins drive, which pins receive, and how strong each driver is. The example uses the SPI signals of a four-layer KiCad board.

## Open the demo board

1. On the FYSA start page, choose **Try an example board… > Demo board**. If using the downloaded ZIP, extract it, choose **Open Design…** and select **Demo_Board.kicad_pcb**.
2. On **Board**, click the end of the **SPI_MOSI** trace at U1. You can also type the name in **Signals** and select it there.

## Check the driver and receiver pins

Look at **Selection** in the side panel. It shows the net, then the selected pin. U1.2 should read **driver**. Purple triangles mark drivers on the board and yellow triangles mark receivers.

![SPI_MOSI is selected. The buttons under the pin set it as a driver or a receiver.](board-pin.png "0.4 66.2 18.6 13.9")

On your own design, select a pin and click **Driver** or **Receiver** to change it. **Driver setup**, lower in the panel, can describe that driver’s frequency, levels and edges. Leave it unchanged here.

## Check the driver strength

Open **Simulation > Models**. The two values for this driver are saved with the demo board, so they are already filled in.

- **Parts** gives U1 an edge of **0.4 ns**.
- **Pin overrides** has **18** in the **Resistance** column of the **U1.2** row. This is the output resistance of the driver, in series with its output.

![Parts sets the model or edge time of a whole part. Pin overrides changes a single pin.](board-models.png "1.9 19.3 96.1 30.1,1.9 57.7 96.1 11.3")

![The 18 Ω output resistance of U1.2 is in the Resistance column of Pin overrides.](board-pin-override.png "21.1 50.6 18.5 17.9")

On your own design, enter the driver as follows:

1. Type the pin, such as `U1.2`, in the box under **Pin overrides** and click **Add pin**.
2. Enter the output resistance in **Resistance**.
3. Set **Role** to **driver**.

You can assign an IBIS file to a part under **Parts** instead.

## Check the SPI signals

Open **Signal Integrity** and click **Check signal integrity**. Select **SPI_MOSI**. It should show an overshoot of **21.2%** and a suggested series resistor of **33 Ω**.

![The rising edge is on the left and the eye at the clock rate is on the right. The dashed trace includes the suggested resistor.](board-si.png "0.4 11.2 9.4 3.7")

This eye uses a PRBS7 pattern at the clock rate set for the board. To choose another frequency or pattern for this net alone, set it under [**Driver setup**](../../guide/board-signals/index.html#set-the-frequency-and-pattern) or use an SI Lab copy as below.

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
