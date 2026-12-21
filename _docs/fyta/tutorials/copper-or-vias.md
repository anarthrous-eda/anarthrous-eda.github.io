## Open the four-layer sandbox board

1. Choose **File > Open Example > Sandbox board (4-layer)**. If using the downloaded ZIP, extract it and open **Sandbox_Board.fyta** under **ExampleDesigns > Sandbox_Board**.
2. Save a working copy with **Ctrl+Shift+S**. Select **Correlations (fast)** on **Conditions > Air model**. Use **Standard** under **Conditions > Mesh > Quality**.
3. On **Parts**, find the buck regulator **U2**. Check that it dissipates **1.2 W** and uses the **VQFN-20 5x5** package. Confirm that U1 dissipates **5 W** and has a heatsink. The board total should be **7.2 W**. Leave the board horizontal in still air at **25 °C**.
4. Press **Run** (**F5**). On **Temperatures**, record **Tj** for U2. This is the junction temperature you want to bring down.

## Try a copper pour

1. Open **Scenarios** and select **Top layer poured**. This fills the whole top layer with copper so heat can spread across the board.
2. Press **Run Scenario**. Find **U2** in the comparison table. Check that **As designed** matches the junction temperature you recorded.
3. Write down **Scenario** and **Change** for U2. A negative change means the junction runs cooler.

## Try thermal vias

1. Select **Vias under U2** and press **Run Scenario**. This starts from the original board again and adds a 4 × 4 array of vias with 0.3 mm drills beneath the regulator.
2. Record the same two readings for **U2**. Look at **Via share** to see how much of the regulator’s heat travels down the vias.

## Decide which change helps most

1. Compare the two **Change** readings for U2. The more negative value gives the greater cooling. Check **U1** and **Q1** too. Does the same option suit all three parts?
2. Use **Show on Board** for each scenario to see how far the cooling extends beyond U2.

> The map shows the change in board temperature. Use the **Scenarios** table for junction temperatures. The **Temperatures** tab keeps the original design’s results.


## Check your comparison

| Junction | As designed | Top layer poured | Vias under U2 |
| --- | ---: | ---: | ---: |
| U2 | 105.6 °C | 84.9 °C | 92.3 °C |
| U1 | 191.8 °C | 136.2 °C | 191.8 °C |
| Q1 | 104.3 °C | 92.7 °C | 104.3 °C |

The full copper layer cools U2 by **20.7 °C** on this board. The vias cool it by **13.3 °C** and carry about **61%** of its heat, but have little effect on the other two parts. The pour gives heat from all three parts room to spread.

The full pour is an idealised case. Check how much uninterrupted copper you can keep when routing. U1 still exceeds its limit in both scenarios.
