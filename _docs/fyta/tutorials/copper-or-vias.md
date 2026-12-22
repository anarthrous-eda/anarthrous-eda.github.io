## Open the four-layer sandbox board

1. Choose **File > Open Example > Sandbox board (4-layer)**. If using the downloaded ZIP, extract it and open **Sandbox_Board.fyta** under **ExampleDesigns > Sandbox_Board**.
2. Save a working copy with **Ctrl+Shift+S**. Check **Base design** in the top menu bar. Select **Correlations (fast)** on **Conditions > Air model**. Use **Standard** under **Conditions > Mesh > Quality**.
3. On **Parts**, find the buck regulator **U2**. Check that it dissipates **1.2 W** and uses the **VQFN-20 5x5** package. Confirm that U1 dissipates **5 W** and has a heatsink. The board total should be **7.2 W**. Leave the board horizontal in still air at **25 °C**.
4. Press **Run** (**F5**). On **Temperatures**, find **Tj** for U2. This is the junction temperature you want to bring down.

## Try a copper pour

1. Open **Scenarios** and set **Compare part** to **U2**. The **Base design** row should show **105.6 °C**.
2. Select **Top layer poured** and press **Run Scenario**. This fills the whole top layer with copper. Read **ΔT** for U2. A negative value means cooling.
3. Click **Compare on Board**. In **Swipe**, select **Top** and drag the white handle across the board. The base design is on the left and the pour is on the right. Look at U1 as well as U2.

## Try thermal vias

1. Return to **Scenarios**. Select **Vias under U2**, then **Copper and vias…**. The list already contains a 4 × 4 array with 0.3 mm drills under the regulator. Leave **Top** unticked. Click **Done**.
2. Press **Run Scenario**, then **Compare on Board**. Zoom in and drag the divider across U2. Select U2 in the **Parts** bar to compare its junction temperatures.

![The right side adds sixteen vias under U2. The pointer reads the copper at one spot. The Parts bar compares the junctions.](sandbox-vias-local.png)

In the **Swipe** menu, choose **Change from design**. Look for the strongest cooling. Switch to **Top layer poured** in the top menu bar. How far does the cooling extend now?

## Decide which change helps most

Back in **Scenarios**, compare the two **ΔT** values for U2. Each row uses the same base. Change **Compare part** to **U1**, then **Q1**. Does the same option suit all three parts?

![Both trials start from the original 105.6 °C junction. The larger reduction is in the poured layer row.](sandbox-compare.png "8 4 10.5 12.5,73.4 50 11.1 34.4")

Select **Vias under U2** again and check **Via share** in the part results. This tells you how much of U2’s heat travels down the vias.

## Check your comparison

| Junction | As designed | Top layer poured | Vias under U2 |
| --- | ---: | ---: | ---: |
| U2 | 105.6 °C | 84.9 °C | 92.3 °C |
| U1 | 191.8 °C | 136.2 °C | 191.8 °C |
| Q1 | 104.3 °C | 92.7 °C | 104.3 °C |

The full copper layer cools U2 by **20.7 °C** on this board. The vias cool it by **13.3 °C** and carry about **61%** of its heat, but have little effect on the other two parts. The pour gives heat from all three parts room to spread.

The full pour is an idealised case. Check how much uninterrupted copper you can keep when routing. U1 still exceeds its limit in both scenarios. Next, [combine the pour and vias](../../guide/scenarios/index.html#test-a-combined-change) and see whether the two benefits add up.
