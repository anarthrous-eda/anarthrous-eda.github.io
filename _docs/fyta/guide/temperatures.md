Read **Temperatures** in two passes. First find the part closest to its limit. Then trace how the heat leaves the assembly. The first check tells you where to act. The second helps you choose what to change.

## Find the hot part

Start with the [QFN still-air result](../set-up-a-board/). Check the **RESULTS** caption for the air model and make sure the run is current. Look for **Fail** and **Warn** on **Temperatures**. Check unchecked parts separately. A missing limit or junction model leaves a question open.

| Reading | Location in this example | Still air |
| --- | --- | ---: |
| F.Cu maximum | Hottest point anywhere on the top layer | 166.2 °C |
| T board | Board beneath U1 | 163.8 °C |
| T case | U1 case top | 171.2 °C |
| Tj | Junction inside U1 | 173.4 °C |
| Tj max | Specified junction limit | 125 °C |

The part with the highest **Tj** need not be the closest to failure. A 95 °C part with a 100 °C limit has less margin than a 110 °C part rated to 150 °C. Match the designator and limit within each row.

## Work out the margin

For a second run set **Conditions > Convection** to **Forced (moving air)**, **2 m/s**, **0°**, same air on both faces. Leave ambient at **25 °C**, U1 at **10 W** and the air model on **Correlations (fast)**. Press **F5**.

![U1 uses 132% of its thermal budget. Compare the 156.8 °C junction directly with the 125 °C limit.](temperatures-forced.png "10 76 26 16,36 76 24 16")

Subtract **Tj** from **Tj max**. Here **125 − 156.8 = −31.8 °C**. The negative margin is the amount of cooling still required at this load and ambient. A temperature difference of 31.8 °C is also 31.8 K.

## Understand budget used

Divide the actual junction rise by the allowable rise above the same ambient. In moving air the actual rise is **156.8 − 25 = 131.8 K**. The allowable rise is **125 − 25 = 100 K**. Their ratio gives **131.8%**, displayed as **132%**.

| U1 in 2 m/s air | Tj | Margin | Budget used | Status |
| --- | ---: | ---: | ---: | --- |
| 10 W | 156.8 °C | −31.8 °C | 132% | Fail |
| 7 W | 117.7 °C | +7.3 °C | 93% | Warn |

Try the second row by typing `7` in **Power** and running again. FYTA warns from 85% up to the limit and fails above 100%. Near a boundary, use the status and temperatures together because the displayed percentage is rounded. Clear the power edit to restore **10 W**.

## Check the model

Return to **Natural (still air)** and rerun for the following check. **Where the heat goes** lists net power leaving the assembly. Group the rows by physical route.

![Top and bottom radiation alone account for about 4.58 W. Include the edges and package surfaces when adding the rows.](heat-balance.png "0.7 25.2 98.2 10.2,0.7 45.8 98.2 10.2")

The faces lose **2.86 + 1.49 = 4.35 W** by convection and **2.24 + 2.34 = 4.58 W** by radiation. The edges and case account for about **1.07 W** more. That brings the total back to **10 W**, allowing for rounding.

The part’s **Vias (W)** column describes heat travelling inside the assembly. Adding it to those external losses would count the same energy twice. A closed balance checks conservation. Use [measurements at a defined location](../../tutorials/estimate-junction/) to check the temperature prediction.
