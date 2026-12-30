This tutorial uses **Board mode**. The **Interfaces** tab finds each I2C bus on a board and checks it at 100 kHz, 400 kHz and 1 MHz against the limits in NXP’s I2C specification, UM10204 Rev. 7.0. The example board has one 3.3 V bus with a controller, three devices, 10 kΩ pull-ups and a connector for a cable. The board is made up for this tutorial.

The I2C lines are open-drain, so a pull-up resistor raises them. The rise time depends on that resistor and on the total capacitance of the traces and devices. The specification limits the rise time from 0.3 to 0.7 of the supply.

## Check the bus

1. On the FYSA start page, choose **Try an example board… > I2C bus**. If using the downloaded ZIP, extract it, choose **Open Design…** and select **I2C_Board.kicad_pcb**.
2. Open **Interfaces**. FYSA shows a page for each kind of interface it finds, here **I2C**. Click **Check I2C buses**.
3. Select the **400 kHz** row. Drag the divider under the table upwards to make the plot larger.

![The bus passes at 100 kHz and fails at 400 kHz. The plot shows the clock and data at the selected speed.](i2c-bus.png "1.4 19.7 6.8 2.8,1.4 39.4 97.2 3.5")

FYSA finds a bus from its net names, here **I2C1_SCL** and **I2C1_SDA**. It reads the pull-ups and the supply from the board. The table has a row for each speed.

| Column | Meaning |
| --- | --- |
| **Rise time** | Slowest rise at any device, on the slower of the two lines |
| **Margin** | Distance from the rise time to its limit. A negative margin is over the limit |
| **Capacitance** | Traces, vias, devices and any off-board capacitance you enter |
| **Pull-up range** | Smallest and largest resistor that meet the limits |
| **Change** | Suggested pull-up, or **Keep** |

The rise takes **444 ns**. This is within the 1000 ns allowed at 100 kHz, but over the 300 ns allowed at 400 kHz. The dashed lines on the plot are at 0.3 and 0.7 of the supply.

## Change the pull-ups

At 400 kHz, **Change** suggests **6.2 kΩ**.

1. Enter **6.2k** in **Pull-up on each line (Ω)** and press **Enter**. FYSA runs the check again.
2. Select the **400 kHz** row. The rise time is now **264 ns**, with a margin of **+12%**.

![With 6.2 kΩ pull-ups the bus passes at 400 kHz.](i2c-pullup.png "15.3 50.6 16.9 3.4,1.4 39.4 97.2 3.5")

The value replaces the board’s pull-ups in the check only. To keep the change, update R1 and R2 in the schematic.

A pull-up can also be too small. Each device must sink the pull-up current while it holds the line LOW. Here the smallest value is **1.37 kΩ**.

## Add the cable

The bus leaves the board at J1. FYSA does not know what is connected there, and **Notes** says so.

1. Enter **100** in **Off-board (pF)** and press **Enter**. It stands for the cable and anything at its far end.
2. Select the **400 kHz** row and open **Checks**.

![The cable raises the bus capacitance to 147 pF, and the rise time fails on both lines.](i2c-cable.png "32.4 50.6 13.5 3.4,2.1 64.8 49.6 3.5,2.1 89.2 49.6 3.5")

The rise time is now **823 ns**, so the bus fails at 400 kHz again. **Checks** lists every limit at the selected speed. Only the rise time fails on each line. **Clock period**, further down, fails too, because the slow edges leave too little time for the clock’s LOW and HIGH periods.

**Change** now suggests **2 kΩ**. Enter **2k** in the pull-up box. The rise time falls to **255 ns** and the bus passes at 400 kHz.

## Enter the figures of an unknown device

Open **Devices**. It gives the leakage and capacitance of each device and where they come from. FYSA has datasheet figures for U1, U2 and U3. It does not recognise U4, so it uses 10 µA and 10 pF, the most that the specification allows a device. These are marked **assumed**.

Suppose that the datasheet of U4 gives 1 µA and 6 pF.

1. Double-click **Leakage** on a **U4** row, type **1** and press **Enter**.
2. Double-click **Capacitance** on the same row, type **6** and press **Enter**.

![The figures of U4 now come from the user. They apply to both lines.](i2c-devices.png "2.1 75.2 93.4 3.5,2.1 92.7 93.4 3.5")

The rise time at 400 kHz becomes **245 ns**. FYSA saves these figures with the project. Clear a cell to return to FYSA’s own figure.

## Read the highest clock

Open **Notes**. The highest clock is **400 kHz**, set by the bus and by the rating of U3. The bus fails at 1 MHz for two reasons.

- **The rise time is over 120 ns.** With the cable connected, no pull-up meets both this limit and the sink current of the devices. The capacitance has to come down.
- **U3 is rated for 400 kHz.** A smaller pull-up cannot change this.

## Check your results

| Setup | SDA capacitance | Rise time | 400 kHz | Highest clock |
| --- | ---: | ---: | --- | ---: |
| As designed, 10 kΩ | 47.3 pF | 444 ns | Fail | 100 kHz |
| 6.2 kΩ | 47.3 pF | 264 ns | Pass | 400 kHz |
| 6.2 kΩ and 100 pF cable | 147 pF | 823 ns | Fail | 100 kHz |
| 2 kΩ and 100 pF cable | 147 pF | 255 ns | Pass | 400 kHz |
| 2 kΩ, cable and U4 figures | 143 pF | 245 ns | Pass | 400 kHz |

## Compare with a measurement

1. Connect an oscilloscope probe to SDA or SCL at the controller. Use a short ground lead.
2. Measure the rise time from 30% to 70% of the supply. Many oscilloscopes measure from 10% to 90% by default, which gives a longer time.
3. Add the input capacitance of the probe to **Off-board (pF)** before you compare. On this board as designed, a 10 pF probe raises the SDA rise time from 444 ns to **537 ns**.

The two will not match exactly. FYSA takes the leakage of every device at its largest, which slows the edge slightly, and some datasheets give only a typical capacitance. If the measured edge is much slower, look for capacitance that is not in the check, such as a cable or a device on another board.

## Use another board

If FYSA does not find a bus, its nets may have other names. Name the bus and its two nets on the command line, and add `--save` to keep it in the project.

    python FYSA.py i2c MyBoard.kicad_pcb --bus SENSORS=NET_A,NET_B --save

If a bus has no pull-up on the board, enter the value of the one fitted elsewhere. Check the supply too, and enter it in **Supply (V)** if it is wrong.

The check covers the electrical limits of the bus. It does not cover addresses, clock stretching or the tolerance of the pull-ups and supply. It is guidance and not a compliance test.

To check the edges of a faster signal, [simulate a routed signal](../routed-signal/).
