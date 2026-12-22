## Thermal interaction between component rows

Air enters at the bottom of the vertical board and warms as it passes successive rows. Junction temperatures in the bottom row are approximately 15 K lower than in the two upper rows. Applying a separate convection correlation to each component underestimates this gradient.

The package model uses thermal resistances derived from single-component measurements. An additional 1.48 K/W accounts for the die-attach delamination reported by Eveloy.

```case
title = "Errors across all fifteen junctions"
kind = "Published measurement"
reference = "Eveloy (2003). All fifteen packages dissipate 3 W each at an ambient temperature of 13.2 °C. Mean absolute error is calculated across all junctions."
columns = ["Air model","Mean absolute","Worst","Bottom row"]
rows = [["Solved, 2 mm","2.6 K","+4.2 K","-2.7 to +4.1 K"],
  ["Solved, 0.5 mm","4.5 K","+7.8 K","+0.1 to +7.7 K"],
  ["Correlations","5.7 K","+13.3 K","+6.5 to +13.3 K"]]
plain = "On the 0.5 mm grid, solved air reduces the maximum absolute error by 5.5 K relative to correlations. The largest remaining errors occur in one package design."
mesh = "Three rows of five parts, 45 W total."
source = "docs/validation-report.md"
weak = "The 2 mm grid gives a smaller mean absolute error for this assembly. Agreement with one set of measurements does not establish grid convergence."
```

## Comparison procedure

With all components powered, record the junction temperature at each position and calculate the error for each row. Change only the [air model](../../guide/air-models/) and repeat the comparison. Retain the individual errors alongside the board average to identify any position-dependent bias.
