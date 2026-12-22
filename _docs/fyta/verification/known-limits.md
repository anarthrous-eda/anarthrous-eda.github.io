## Where FYTA can read low

A low temperature prediction can hide a cooling problem. On the [single PQFP](../single-part/) solved air missed the junction by up to 6.5 K. In the [vented stack](../module/) it missed the hottest mean rise by 11.5 K. Those errors belong to different readings and different designs. Neither is a universal allowance.

## Where FYTA can read high

On the [populated board](../populated/), correlations overpredicted one junction by 13.3 K. Before adding a heatsink, check the air path and the package resistance. For [flow over a cube](../air/), the LVEL model overpredicted heat transfer. That can make the predicted temperature too low.

## What remains untested

The published comparisons leave several questions open.

- **Sealed enclosures.** The stack had open vents. Check enclosure walls and internal air temperatures separately.
- **Heatsinks.** Vendor ratings and correlations give a reference. The report has no measured heatsink comparison.
- **Forced flow across populated boards.** The wind tunnel held a single part. The fifteen-part comparison used still air.
- **Turbulence and crowded hot channels.** Repeat the test at full load with the actual obstructions in place.

## Check your own board

Record ambient, dissipated power, orientation and airflow. Match the sensor location to the [temperature you read](../../guide/temperatures/). If you fitted a package resistance at one load, keep it fixed and check another load. Refine the grid and record how far the predicted hot spot moves.
