**Verification** assesses how closely the board and air solvers reproduce known solutions for specified geometries and boundary conditions. **Validation** compares predictions with measurements on physical assemblies. Manufacturer data provide a separate reference because published thermal resistances may themselves come from simulations.

## Summary of results

| Analysis | Reference case | Selected result |
| --- | --- | --- |
| [Board conduction](conduction/) | Straight copper fin, maximum triangle area 0.1 mm² | Base heat flow error +0.002 % |
| [Spreading resistance](spreading/) | Circular source on a thin copper plate | Mean source temperature rise error −0.078 % |
| [Convection and radiation](air/) | Heated cube in channel flow, laminar model | Heat transfer coefficient error −3 % overall and +20 % on the top face |
| [Package thermal resistance](packages/) | WQFN-16 on a JESD51-7 board with four thermal vias | θJA 30.5 % above the data-sheet value. [Via layout and mesh sensitivity](packages/index.html#wqfn-16-sensitivity-to-thermal-vias) |
| [LM1117 tab copper](packages/index.html#dpak-and-d2pak-tab-copper) | DPAK and D2PAK without thermal vias | θJA 18.7 % above the data-sheet value for DPAK and 25.1 % below for D2PAK |
| [Copper coins, heatsinks and fans](cooling/) | Bonded copper insert carrying 10 W | Temperature drop error −0.036 % |
| [Single PQFP](single-part/) | Still air to 4 m/s | Solved air underpredicts junction temperature by 3.9 to 6.5 K |
| [Populated board](populated/) | Fifteen PQFPs at 3 W each | Mean absolute junction temperature error 4.5 K on a 0.5 mm grid |
| [Vented module](module/) | Nine sensor positions per board | Mean temperature rise error ranges from +4 % at minimum load to −17 % at maximum load |

## Error definitions

Signed error is the FYTA result minus the reference value. A positive value indicates overprediction. For temperature comparisons, the percentage error uses the reference **temperature rise above ambient** as the denominator. A temperature difference of 1 K is equivalent to 1 °C.

Mean absolute error is the average of the absolute differences at individual measurement locations. Rounding can obscure small differences between the displayed values.

## Scope and reproducibility

Each result applies to the stated geometry, material properties and operating conditions. The [validation limits](known-limits/) describe the main sources of uncertainty and gaps in experimental coverage.

The [energy balance](self-check/) provides a conservation check for an individual simulation. The [reproduction procedure](check-it-yourself/) lists the example settings and commands for the [FYTA source revision of {{version.date}}](https://github.com/anarthrous-eda/FYTA/tree/{{version.commit}}).
