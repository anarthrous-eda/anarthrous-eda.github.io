**Board check** compares the layout with 48 geometry rules. It measures distances, lengths and counts in the copper, so it needs no driver models. Use it for a first review of a layout, before or beside the simulations.

## Run the check

1. [Open the design](../board-set-up/) and tag its fast and sensitive signals. The tags decide which nets several of the checks apply to.
2. Open **Board check** and click **Run board check**. **Run** at the right of the tabs includes it too.

The tiles count the checks that failed, gave a warning, passed or were not made. **Not checked** means that the board has nothing for the check to look at, or that a value is missing. It is never counted as a pass. **Checks and limits** gives the reason.

| Group | Examples of what it checks |
| --- | --- |
| **Signal reference** | Traces over a split or void, near the edge of a plane, or changing layer with no ground via or capacitor nearby |
| **Crosstalk and spacing** | Spacing to other traces, pairs and connector nets, traces over each other on neighbouring layers, tight meanders |
| **Trace and via routing** | Stubs, sharp bends, changes of width, loose ends, long nets with no termination, impedance off target |
| **Differential pairs** | Leg matching, legs split apart, unequal vias, series parts out of line |
| **Power and ground** | Missing or distant capacitors, shared capacitor vias, narrow necks, copper islands |
| **Connectors, ESD and clocks** | Distance from a connector to its chip, order of the ESD part, distance from a crystal to its chip |

## Read a finding

**Findings** lists the places that break a rule, with failures before warnings. Select a row to read what the rule is for and what to change.

![The first finding on the Demo Board. The text below the table gives the rule, the advice and the source of the limit.](board-check.png "0.9 32.2 74.3 3.1,0.4 86.6 63.6 7.8")

In this example, **SPI_SCK** runs 0.20 mm from the sensitive net **AIN** for 16.0 mm. The rule asks for three times the height above the reference plane. The height here is 0.12 mm, so the limit is 0.36 mm.

Click **Show on board**, or double-click the row, to go to the place. The stretch is marked in white and each open finding has a red ring.

![SPI_SCK and AIN after Show on board. The white lines mark the stretch where they run too close.](board-check-place.png)

Some findings also have a button for the tab that analyses the same effect. For this one, **Open in Coupling** leads to the crosstalk estimate. Use that result to decide whether the spacing matters.

## Accept a finding

1. Select the finding and click **Accept…**.
2. Type why it is acceptable on this board.

An accepted finding no longer counts, and its check can pass. FYSA saves the note in the project. If the copper around that place changes, the finding opens again. To review the notes, select **Show accepted**. **Take back** removes one.

## Change a limit

Open **Checks and limits**. Double-click a value in the **Limit** column and type your own. FYSA runs only that check again. Clear the value to return to the limit supplied with FYSA.

![Spacing for check X2, changed from 3 to 2 times the height. Its source now reads Yours.](board-check-limits.png "7.9 61.3 58 2.1")

With the spacing at **2** times the height, the limit is 0.24 mm and the example still fails. At **1.5** times, the limit is 0.18 mm and it passes.

The last column gives the source of each limit:

| Source | Result when the rule is broken |
| --- | --- |
| A published guide, such as TI SPRAAR7 or LearnEMC | **Fail** |
| **FYSA’s starting value, no published source** | **Warning** |
| **Yours** | **Fail** |

Treat a starting value as a prompt to look, and replace it with the rule of your own team or parts where you have one. A published limit is general advice for the boards its author had in mind.

Clear the box beside a check, or beside a group, to leave it out.

## Correct the net groups and part types

FYSA sorts the nets and parts from their names, tags, values and footprints. Look through both lists on a new design, because a net in the wrong group misses some checks.

| Group | Nets in it |
| --- | --- |
| **high-speed pair** | Differential pairs, except those named as slow signals such as CAN or a current sense |
| **critical** | Clocks, SPI, DDR and nets tagged as aggressors |
| **sensitive** | Nets tagged as victims |
| **other** | The rest. Most checks skip these |

1. Open **Net groups** or **Part types** and select one or more rows.
2. Choose the group or type, then click **Set for the selected rows**.
3. Click **Run board check** again.

Choose **as FYSA sorts it** to undo a correction.

## What the check does not cover

- **Electrical performance.** A pass does not show that a signal works, and a failure does not show that it does not. Use [the analyses](../board-run/) for signals that matter.
- **Manufacturing.** Clearances, annular rings and drill sizes belong to the design rules of your PCB editor.
- **Inside a chip.** A termination or ESD structure inside a part is not visible in the layout.
- **Matching of DDR, PCIe, USB and MIPI pairs.** Their pages on [**Interfaces**](../board-run/index.html#check-an-interface-against-its-own-limits) judge it.

Distances to a capacitor are straight lines on the board and not a loop inductance.

## Run the check from the command line

With FYSA [run from source](https://github.com/anarthrous-eda/FYSA), `check` prints the same findings:

    python FYSA.py check MyBoard.kicad_pcb
    python FYSA.py check MyBoard.kicad_pcb --rules
    python FYSA.py check MyBoard.kicad_pcb --limit X2.height=2 --save

`--rules` lists every check with its limits and sources. `--fail-exit` returns status 1 when a check fails or gives a warning, for use in a script.
