## Add the outward routes

Run the 10 W QFN example in still air with **Base design** selected. Open **Temperatures** and find **Where the heat goes**.

![Read both faces, the edges and the package surfaces in the heat balance.](heat-balance.png)

| Route | Power leaving |
| --- | ---: |
| Face convection | 2.86 + 1.49 = 4.35 W |
| Face radiation | 2.24 + 2.34 = 4.58 W |
| Edges and package | 1.07 W |
| **Total** | **10.00 W** |

The **Vias (W)** reading follows energy inside the board. Adding it again would count heat twice. If you have a cold plate or other fixed contact, include its signed contribution to the external balance.

## Check the solver status

Under **Model**, read the energy balance error and convergence status. If the solve hit an iteration limit, check **Messages** before trusting the result. Use full precision where available because the displayed routes are rounded.

A board can lose exactly 10 W and still run too hot in the model if you entered too little airflow. Compare a second operating point with [a measurement at a known location](../../tutorials/estimate-junction/).
