The other pages test shapes with a known answer. Your board does not have one. But some things must be true on any board, and FYPA checks them after a solve.

![Whatever flows into a piece of copper must flow out again. The self-check tests this on your own board.](fig:balance)

## What must balance

| Check | What must be true | Limit |
| --- | --- | --- |
| Current in the copper | It is zero at every mesh point that is not a pad or a via. What enters each piece of copper also leaves it | 1 µA per amp of load |
| Loads | Each load receives the current you set | 1 µA per amp of load |
| Vias and series resistors | Current in one end equals current out of the other | 1 µA per amp of load |
| Sources and loads | Total supplied equals total used | 1 µA per amp of load |
| Current density map | Heat added up from the map equals heat from the solve | 0.01 % of the loss |
| Power | Power put into the copper equals power lost in it | 0.01 % of the loss |

If one fails, the design report and the Messages log carry a warning.

## What two real solves gave

| | Altium Sandbox | KiCad Sandbox |
| --- | --- | --- |
| Triangles | 1,136,169 | 12,390 |
| Load current, and the limit it sets | 19 A, 19 µA | 1 A, 1 µA |
| Worst mismatch at a load | 34.8 nA | 13.3 nA |
| Worst mismatch in a via or series resistor | 73 pA | under 0.1 pA |
| Time taken | 0.34 s | 0.005 s |

Both boards were solved at the default mesh. The worst load mismatch is more than 70 times smaller than its limit.

## Does it notice a fault?

Faults were put into good results on purpose. Each of these was flagged:

- a 10 nV change at three points of the mesh
- a load current 0.1 % out
- a via resistance 5 % out
- a current density map 1 % out.

It also found a real fault. After a solve with self-heating, FYPA had worked out copper loss and current density as if the copper were cold, so both read too high. That is fixed.

## What it cannot tell you

> A pass means the solve agrees with itself. It does not mean the mesh is fine enough, or that your loads and copper thickness are right.

- **Mesh error passes.** Current balances on a coarse mesh too. Solve again with **Accurate** quality and see if your answer moves.
- **Voltage sources and regulators** are not checked.
- **Quick re-solves are skipped by default.** If only a value changed, such as a load current, the report says "Skipped (value-only re-solve)". Choose **Every solve** in **Settings > Solver** to check those as well.
- **Large pads at a high voltage** get a wider limit, to allow for rounding. On the KiCad Sandbox's 5 V load pad it is about 41 µA, so a smaller fault there would pass.

## How much a finer mesh changes

The Altium Sandbox was solved twice, the second time with every triangle half the size:

| Result | Default mesh, 0.6 mm | 0.3 mm | Change |
| --- | --- | --- | --- |
| Largest drop | 99.4483 mV | 99.4554 mV | +0.007 % |
| Drop that moved most (a neck) | 2.4210 mV | 2.4405 mV | +0.80 % |
| Copper loss, all rails | 256.7944 mW | 256.9242 mW | +0.051 % |
| Peak density that moved most (the same neck) | 17.5 A/mm² | 20.6 A/mm² | +17.8 % |

Voltage and loss have settled at the default mesh. Peak density at a sharp corner has not, for the reason given under [current density](../current-density/#at-a-sharp-inside-corner).
