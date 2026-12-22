## Test conditions and package calibration

The test assembly comprised a 28 mm PQFP dissipating 3 W on a vertical SEMI board. A test die measured the junction temperature. The FYTA model uses the board geometry from Eveloy’s drawing. The junction-to-board thermal resistance was fitted to the still-air measurement using correlations and held at **13.2 K/W** for all subsequent simulations.

```case
title = "Junction temperature at four air speeds"
kind = "Published measurement"
reference = "Lohan and Davies, reported by Eveloy (2003). All temperatures in °C."
columns = ["Speed","Measured","Solved air","Correlations"]
rows = [["Still","80.6","76.7","80.6"],
  ["1 m/s","67.3","60.8","66.4"],
  ["2 m/s","58.8","52.4","60.4"],
  ["4 m/s","48.2","43.9","54.4"]]
plain = "At 2 m/s, correlations overpredict junction temperature by 1.6 K and solved air underpredicts it by 6.4 K. At 4 m/s, the respective errors are +6.2 K and −4.3 K."
mesh = "Solved air on the converged 0.5 mm grid."
source = "docs/validation-report.md"
weak = "The still-air measurement supplied the calibration point for the correlation model. At the same package resistance, solved air underpredicts the still-air junction temperature by 3.9 K."
chart = "Measured junction temperature and solved-air prediction in °C. The model underpredicts temperature at all four air speeds."
```

## Applicability to populated boards

For the isolated PQFP, the correlation model agrees with measurements to within 2 K at 1 and 2 m/s. The [populated-board study](../populated/) assesses the additional effect of air heated by adjacent components.
