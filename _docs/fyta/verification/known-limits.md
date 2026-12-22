## Observed prediction errors

The magnitude and direction of the error depend on the assembly, operating conditions and quantity under comparison.

- **Junction temperature.** Solved air underpredicted the [single PQFP](../single-part/) junction temperature by up to 6.5 K. On the [populated board](../populated/), correlations overpredicted one junction temperature by 13.3 K.
- **Mean board temperature rise.** At maximum power, solved air underpredicted the mean rise in the [vented module](../module/) by 11.5 K.
- **Heat transfer coefficient.** The LVEL model overpredicted the mean coefficient for the [heated cube](../air/) by 24 %. Overestimating convective cooling can lead to an underestimate of component temperature.

These case-specific errors do not establish a general design margin.

## Limits of experimental coverage

| Configuration | Available evidence |
| --- | --- |
| Sealed enclosure | The chassis study used open vents at the top and bottom. |
| Heatsink assembly | The published comparisons cover analytical models and manufacturer ratings. The report includes no measured heatsink temperatures. |
| Forced airflow over a populated board | The wind tunnel study used a single package. The fifteen-package study used still air. |
| Turbulent flow and restricted channels | The cube and vented module studies show substantial errors in local heat transfer and at high power respectively. |

## Hardware validation procedure

Record ambient temperature, dissipated power, board orientation and airflow. Compare the [simulated temperature](../../guide/temperatures/) with the measurement at the same physical location. For a model calibrated at one load, retain the fitted parameters and validate at a second load.

Refine the grid independently and record changes in both peak temperature and hot spot location. For restricted channels, include the installed obstructions and test at maximum operating power.
