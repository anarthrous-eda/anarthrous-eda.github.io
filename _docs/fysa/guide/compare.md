In **What-if mode**, **Compare** keeps one result as **A** and shows every later result as **B**. Use it to see what a change does before you keep it.

## Compare a change

This example uses **New… > Multi-drop bus**. One driver feeds three receivers, each on a short branch.

1. Wait for the first run, then click **Compare** above the schematic. The present result becomes **A**.
2. Select the branch **S2** and change its **Length** from **8 mm** to **300 mm**. The new result is **B**.
3. Open **Inspector > Receivers** and select **U2**.

![Compare is above the schematic. Receivers lists A, B and the difference for the selected receiver.](compare.png "22.3 15.1 27.4 5.2,72.8 14.1 27.2 54.1")

The long branch belongs to U3, but U2 fails. Its low margin falls from **281.1 mV** to **−36 mV**, because the reflection from the long branch reaches the other receivers. On the plot, A is faint and B is at full strength.

## Start again or finish

| Control | Effect |
| --- | --- |
| **Replace A** | Keeps the present result as the new **A** |
| **Clear A** | Ends the comparison and returns to **Probe** |
| **Ctrl+Z** | Undoes the change to the circuit |

FYSA compares runs that have the same corner and sweep values. A dash means that **A** has no matching run.

**A** lasts until you clear it or open another link. It is not saved in the `.whatif` file or the report. A copy of a board signal also keeps the original circuit. Choose **Simulate > Compare with Original Board** to use that as **A**.
