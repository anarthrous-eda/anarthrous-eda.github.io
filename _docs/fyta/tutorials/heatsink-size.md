U1 already has a small heatsink. You can increase its footprint to **25 × 25 mm**, but the available height is still **10 mm**. Test that change first. If the junction stays over its limit, find out whether a lower power mode could help.

## Establish the starting point

1. Open a fresh **File > Open Example > Sandbox board (4-layer)**. For the download, extract the ZIP and open `ExampleDesigns/Sandbox_Board/Sandbox_Board.fyta`. Save a working copy with **Ctrl+Shift+S**.
2. Check **Parts**. U1 dissipates **5 W** and has **Tj max** of **85 °C**. Leave U2 at 1.2 W and Q1 at 1 W.
3. Under **Conditions**, use **Correlations (fast)**, **Standard** mesh quality and a horizontal board in still air at **25 °C**. Leave radiation on.
4. Press **F5**. On **Temperatures**, record U1’s **Tj**, **T case** and **Heatsink (W)**. Scroll the parts table to the right if necessary.

The last figure is the power passing into the heatsink. Only about **0.61 W** of the 5 W takes that route. The rest leaves U1 by other paths, mainly through the board.

## Enlarge the heatsink

1. On **Parts**, select U1 and press **Heatsink…**. Check the existing **7 × 7 × 10 mm** plate fins. Press **Edit…**.
2. Clear **Keep in the heatsink library** for this trial. Enter `U1 test` as the part number. Under **Size**, set both **Length (X)** and **Width (Y)** to **25 mm**. Leave **Height** at 10 mm and **Base thickness** at 2 mm.
3. Under **Fins**, choose **Count and thickness** for **Set by**. Leave five fins at **0.75 mm** thick. The gap should now be about **5.31 mm**. Keep the original aluminium and black anodised finish.

![Change both dimensions. Holding the fin count and thickness fixed lets the gaps widen as the heatsink grows.](heatsink-size.png "9.8 19.8 24.8 7.8,9.8 69.5 24.8 16")

Press **Create**, then **OK**. Keep the heatsink centred on the case with the original interface. Check the overhang on **Board** before pressing **F5** again. On a real assembly, check the neighbours’ heights and mounting clearances too.

## Follow the heat

![Top copper under the 7 mm and 25 mm heatsinks. The white outlines show the components. Both runs use 5 W at U1.](heatsink-7.png "compare|heatsink-25.png|7 mm|25 mm")

| Reading | 7 mm square | 25 mm square |
| --- | ---: | ---: |
| Heat into the heatsink | 0.61 W | 2.45 W |
| U1 case | 181.9 °C | 96.3 °C |
| U1 junction | 191.8 °C | 127.7 °C |
| U2 junction | 105.6 °C | 102.3 °C |
| Q1 junction | 104.3 °C | 101.2 °C |

The larger heatsink takes about **49%** of U1’s power. The case cools by **85.6 °C**, but the junction cools by only **64.1 °C**. More heat now travels from the junction through the case, so the temperature drop along that path grows.

## Try a lower power mode

The 25 mm heatsink still leaves U1 **42.7 °C over** its limit. Keep it fitted. Change only U1’s **Power** to **2.5 W** and rerun. Has the hottest patch moved?

> U1 should now read about **81.0 °C**. That gives just **4.0 °C** of margin and uses about **93%** of the thermal budget. The hottest point on the top copper has moved to U2.

If the processor must dissipate 5 W continuously, neither heatsink meets the requirement. If the lower power mode is available, check it against the highest expected ambient temperature and the actual interface before relying on that small margin.
