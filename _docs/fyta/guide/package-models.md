The board calculation tells you how hot the copper gets. To estimate the temperature inside a component, FYTA needs a path from its junction to the board and another to the top of the case. The thermal table in the component data sheet is the place to start.

## Match the part and package

Open **QFN 10 W (KiCad)**. On **Parts**, check **Editing** shows **Base design**, tick **Parts with power only** and find U1. Values in grey italics come from the design or the library. Hover over a cell to check where it came from. Typing a replacement overrides that value. Clear the edited cell to recover the underlying value.

![U1 has thermal values in the design even though the Package cell is empty. Read the three resistance columns in order and check Tj max.](qfn-base-load.png "52.4 75.7 7.3 19.3,59.7 75.7 27.5 19.3,87.2 75.7 8.8 19.3")

For your own part, use **Package** to select a starting model. The library represents an example device in that package. Check the manufacturer's exact part number, package suffix and exposed pad before keeping its values. With **Base design** selected, **Auto Setup** can suggest values from the design and matching data sheets. Review the selected package column and the quoted text before applying them.

## Choose the right resistance

| Parts column | Physical path | QFN example |
| --- | --- | ---: |
| θJC | Junction to the top of the case, including the path towards a case-mounted heatsink | 5 °C/W |
| θJB | Junction to the board through the leads | 3 °C/W |
| θJC bot | Junction to the underside tab or exposed pad | 1 °C/W |
| Tj max | Junction limit for the component | 125 °C |

Read the data sheet’s definition of **case**. For a power device it may mean the drain tab underneath. Entering that figure in the top column gives a case-mounted heatsink an unrealistically easy path to the junction.

If you only have **θJA**, check [the JEDEC board exercise](../../tutorials/junction-to-ambient/). That figure includes the test board and its surroundings. Substituting it for θJB would count part of the board path again.

## Confirm which model ran

Run the QFN in 25 °C still air, horizontal with components up, radiation on, **Correlations (fast)** and **Standard** mesh. On **Temperatures**, scroll right to **Model**.

![FEM + 2R (exposed pad) confirms the underside path. About 7.31 W of U1’s 10 W travels through vias in the footprint.](heat-routes.png "32.5 3.2 9 91,75.6 3.2 23.7 91")

With the large centre pad and a bottom resistance, FYTA uses **θJC bot** in place of the path through all the leads. Check the result numerically. The part loses about **0.44 W** through its case, leaving **9.56 W** for the board. Across **1 °C/W** that gives a drop close to **9.6 °C**. The displayed junction and board temperatures differ by **173.4 − 163.8 = 9.6 °C**.

If **Model** says **FEM + pad tie**, FYTA can spread heat between the pads but lacks a junction model. Check the package values before assessing a limit. For a physical case or lead measurement, use the [Ψ parameters for this installation](../../tutorials/estimate-junction/).

## Check a package assumption

If the manufacturer gives a range for the same thermal path, keep the nominal value in the base. Choose **Scenarios > New scenario…**, give the trial a name and open **Parts**. Enter the upper value for that path only. Check **Changes from base** before pressing **F5**.

In **Scenarios**, choose the part under **Compare part** and check its junction change and remaining margin. If the copper looks almost identical in **Swipe**, check **Tj** and **T board** on **Temperatures**. A change inside the package can move the junction temperature while leaving the board temperature nearly unchanged.
