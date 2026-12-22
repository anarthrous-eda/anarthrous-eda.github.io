## External heat transfer

Solve the 10 W QFN example in still air with **Base design** selected. On **Temperatures**, the **Where the heat goes** table lists the net heat transfer to the surroundings.

![Heat loss from the board faces, edges and package surfaces in the 10 W QFN example.](heat-balance.png)

| Route | Power leaving |
| --- | ---: |
| Face convection | 2.86 + 1.49 = 4.35 W |
| Face radiation | 2.24 + 2.34 = 4.58 W |
| Edges and package | 1.07 W |
| **Total** | **10.00 W** |

The **Vias (W)** column reports internal heat transfer. Including it in the external balance would count the same energy twice. For a cold plate or other fixed-temperature contact, include the signed heat flow through the interface.

## Convergence and interpretation

Under **Model**, review the energy balance error and convergence status. If the solver reaches an iteration limit, inspect **Messages** for details. Rounding of the displayed heat flows can introduce a small discrepancy in the total.

A closed energy balance establishes conservation of energy. An incorrect airflow assumption can still produce a significant temperature error. For independent validation, compare the prediction at a second operating point with [a measurement at a defined location](../../tutorials/estimate-junction/).
