A buck regulator draws **500 mA at 12 V** and supplies an external load with **960 mA at 5 V**. How many watts should you enter on the board? Use U2 on the sandbox board to check your calculation, then try a more efficient regulator in the same package.

## Find the loss

1. Multiply the input voltage by the input current in amps. The regulator draws 12 × 0.50 = **6 W**.
2. Multiply the output voltage by the output current. The load receives 5 × 0.96 = **4.8 W**.
3. Subtract the output from the input. U2 dissipates **1.2 W**. The external load takes its 4.8 W away from this board.

For this exercise the other two parts have their own supplies. If the load were on the board, you would also account for its losses where they occur.

## Start with the saved power

1. Choose **File > Open Example > Sandbox board (4-layer)**. If using the download, extract the ZIP and open `ExampleDesigns/Sandbox_Board/Sandbox_Board.fyta`. Save a working copy with **Ctrl+Shift+S**.
2. With **Base design** selected in the top menu bar, open **Parts**. Check U1 at **5 W** with its heatsink, U2 at **1.2 W** and Q1 at **1 W**. Leave **Simple** ticked for now. The total should be **7.2 W**.
3. Under **Conditions > Air model**, choose **Correlations (fast)**. Use **Standard** mesh quality and keep the board horizontal in still air at **25 °C**. Press **F5**.
4. Find **U2** on **Temperatures**. Its junction should be near **105.6 °C**. Record this as your check on the rail entries.

## Enter the supply rails

On **Parts**, clear **Parts with power only** so U2 stays visible while you edit it. Select U2. In **Supply rails of U2**, press **Add Rail** twice. Enter these values, leaving **Pins** blank.

| Rail (net) | Voltage (V) | Current (A) | Output | Power (W) |
| --- | ---: | ---: | --- | ---: |
| VIN | 12 | 0.50 | No | 6 |
| VOUT | 5 | 0.96 | Yes | −4.8 |

Tick **Output** on VOUT only. Both currents are positive. Untick **Simple** for U2 so FYTA uses the rail entries. The total at the bottom of the rail table should be **1.2 W**.

![U2 uses the rail calculation when Simple is clear. Output tells FYTA to subtract the 4.8 W delivered to the load.](rails-base-setup.png "26.2 34.6 13 3.7,20.3 89.5 9.5 3.8,93.9 94.8 5.4 2.7")

> If U2 shows **10.8 W**, FYTA has added both rails. Check **Output** before running. If editing VIN has no effect on the part’s power, check **Simple**.

Press **F5** and compare U2 with your first run. If **Run** stays grey because the loss is unchanged, hold **Ctrl** and click **Run**. Both ways of entering the loss should give the same temperature.

## Deliver the same output

1. In **Scenarios**, choose **New scenario…** and call it **450 mA input**. Open **Parts** and check the name beside **Editing**.
2. Select U2. In **Supply rails of U2**, change only **Current (A)** on **VIN** to **0.45**. Leave **Simple** clear and **VOUT** at 5 V, 0.96 A with **Output** ticked.
3. The input falls to **5.4 W**. The load still receives **4.8 W**. Check for **0.6 W** at U2 and **6.6 W** on the board, then press **F5**.
4. In **Scenarios**, set **Compare part** to **U2**. Select **450 mA input** and click **Compare on Board**. On **Top**, zoom in and drag the **Swipe** handle across the regulator.

![The left side uses 500 mA at the input and the right uses 450 mA. Select U2 in the Parts bar to read the junction change.](rails-loss-local.png)

Choose **Change from design** in the **Swipe** menu and zoom out. How far does the cooling reach? Check **U1** under **Compare part** before looking at the table.

| Reading | 500 mA in | 450 mA in |
| --- | ---: | ---: |
| Efficiency | 80.0% | 88.9% |
| U2 heat load | 1.2 W | 0.6 W |
| Board total | 7.2 W | 6.6 W |
| U2 junction | 105.6 °C | 73.1 °C |
| U1 junction | 191.8 °C | 191.0 °C |

U2 cools by about **32.5 °C**. U1 barely changes and still exceeds its own limit. To see what can help U1, try [sizing a heatsink](../heatsink-size/) on a fresh copy.
