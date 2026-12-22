Current and power must balance in any correct solution, including one with no reference value. FYPA tests both after a solve.

![Current entering a piece of copper equals the current leaving it.](fig:balance)

## Balance tests

| Test | Condition | Limit |
| --- | --- | --- |
| Current in the copper | It is zero at every mesh point that is not a pad or a via. What enters each piece of copper also leaves it | 1 µA per amp of load |
| Loads | Each load receives the current you set | 1 µA per amp of load |
| Vias and series resistors | Current in one end equals current out of the other | 1 µA per amp of load |
| Sources and loads | Total supplied equals total used | 1 µA per amp of load |
| Current density map | Heat added up from the map equals heat from the solve | 0.01 % of the loss |
| Power | Power put into the copper equals power lost in it | 0.01 % of the loss |

A failed test produces a warning in the design report and the Messages log.

## Results on the example boards

| | Altium Sandbox | KiCad Sandbox |
| --- | --- | --- |
| Triangles | 1,136,169 | 12,390 |
| Load current, and the limit it sets | 19 A, 19 µA | 1 A, 1 µA |
| Worst mismatch at a load | 34.8 nA | 13.3 nA |
| Worst mismatch in a via or series resistor | 73 pA | under 0.1 pA |
| Time taken | 0.34 s | 0.005 s |

Both boards were solved at the default mesh. The worst load mismatch is more than 70 times smaller than its limit.

## Fault detection

Faults were introduced deliberately into correct results. Each of these was detected:

- a 10 nV change at three points of the mesh
- a load current 0.1 % out
- a via resistance 5 % out
- a current density map 1 % out.

The self-check also identified a fault in FYPA. After a solve with self-heating, copper loss and current density were calculated for cold copper, so both read too high. This has been corrected.

## Limitations

> A pass establishes that the solution is self-consistent. It does not establish that the mesh is fine enough or that the loads and copper thickness are correct.

- **Mesh error is not detected.** Current also balances on a coarse mesh. Solve again with **Accurate** quality and compare the results.
- **Voltage sources and regulators** are not checked.
- **Quick re-solves are skipped by default.** If only a value changed, such as a load current, the report says "Skipped (value-only re-solve)". Choose **Every solve** in **Settings > Solver** to check those as well.
- **Large pads at a high voltage** get a wider limit, to allow for rounding. On the KiCad Sandbox's 5 V load pad it is about 41 µA, so a smaller fault there would pass.

## Mesh sensitivity

The Altium Sandbox was solved twice, the second time with every triangle half the size:

| Result | Default mesh, 0.6 mm | 0.3 mm | Change |
| --- | --- | --- | --- |
| Largest drop | 99.4483 mV | 99.4554 mV | +0.007 % |
| Drop that moved most (a neck) | 2.4210 mV | 2.4405 mV | +0.80 % |
| Copper loss, all rails | 256.7944 mW | 256.9242 mW | +0.051 % |
| Peak density that moved most (the same neck) | 17.5 A/mm² | 20.6 A/mm² | +17.8 % |

Voltage and loss have converged at the default mesh. Peak density at a sharp corner has not, for the reason given under [current density](../current-density/index.html#at-a-sharp-inside-corner).
