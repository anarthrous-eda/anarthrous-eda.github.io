On **Parts**, give each component the power it turns into heat at the operating point you want to check. For a regulator this is its electrical input less the power it delivers. For a resistive heater it may be the entire input.

## Enter a single loss

Open a copy of `Sandbox_Board.fyta` from the download. In each row, **Simple** tells FYTA to use the **Power** cell. Type a value and press **Enter**. A bare number is in watts. For a 350 mW loss you can enter `0.35` or `350mW`.

![The three Simple entries add to 7.2 W. Spread power is zero. Compare the individual rows with the total at the top right.](sandbox-parts.png "24.1 46.6 12.6 52,87.2 3 12.6 15.4,0.5 17.8 16.9 15")

| Part | Calculation | Heat load |
| --- | --- | ---: |
| Current-sense resistor | 20 A squared × 0.005 Ω | 2 W |
| Linear regulator, ignoring quiescent current | (12 V − 5 V) × 0.5 A | 3.5 W |
| Buck regulator U2 | 12 V × 0.5 A − 5 V × 0.96 A | 1.2 W |

The first two are separate calculation examples. Leave the sandbox at **U1 = 5 W**, **U2 = 1.2 W**, **Q1 = 1 W**. Its total is **7.2 W**.

## Calculate a loss from supply rails

1. Clear **Parts with power only** so U2 stays visible as you edit it. Select **U2** and press **Add Rail** twice.
2. Enter **VIN**, **12 V**, **0.50 A**. Leave **Output** clear.
3. Enter **VOUT**, **5 V**, **0.96 A**. Tick **Output** for this rail. Leave both currents positive.
4. Clear **Simple** for U2. The calculated loss should still be **1.2 W**. Ticking **Simple** again returns to the single figure and keeps the rail entries.

![The Output tick subtracts 4.8 W. If the rail total shows 10.8 W, both rails are being added.](rail-setup.png "29.9 31.7 15.1 6.8,22.6 83.5 10.4 5.9,91 90 7.4 5.2")

In this exercise the load is external. If it sits on your board, assign its own losses where they occur. Assigning the full 6 W to U2 as well as the 4.8 W to the load would count the output twice.

## Account for the rest of the board

Use **Spread power** for small losses you have left out of individual rows. For example, eight small parts at 25 mW each add **0.20 W**. If these were extra losses on the example, the total would rise from **7.2 W** to **7.4 W**.

Choose **Evenly over the board** for a distributed estimate, or spread the power over the parts with no assigned loss. Check **Side** if the loads sit mostly on one face. Enter a concentrated group separately if you need its local temperature.

## Check the total after a change

Leave spread power at zero. With U2 on rails, lower VIN current to **0.45 A**. The new loss is **0.6 W** and the board total is **6.6 W**. If the total stays at 7.2 W, check which input mode is active. You can make the same change to a fresh copy by [importing a spreadsheet](../import-part-data/).
