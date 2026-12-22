## Set the package once

A test die measured the junction of a 28 mm PQFP dissipating 3 W on a vertical SEMI board. The board was reconstructed from Eveloy's drawing. The junction-to-board resistance of **13.2 K/W** was chosen to match the still-air reading with correlations. The moving-air tests keep it fixed.

```case
title = "Junction temperature at four air speeds"
kind = "Published measurement"
reference = "Lohan and Davies, reported by Eveloy (2003). All temperatures in °C."
columns = ["Speed","Measured","Solved air","Correlations"]
rows = [["Still","80.6","76.7","80.6"],
  ["1 m/s","67.3","60.8","66.4"],
  ["2 m/s","58.8","52.4","60.4"],
  ["4 m/s","48.2","43.9","54.4"]]
plain = "At 2 m/s the correlations read 1.6 K high and solved air reads 6.4 K low. At 4 m/s solved air comes closer."
mesh = "Solved air on the converged 0.5 mm grid."
source = "docs/validation-report.md"
weak = "The exact still-air match for correlations is a fitted point. Solved air starts 3.9 K low."
chart = "Measured and solved junction temperatures in °C. Solved air reads low at every speed."
```

## Which model should I use?

For this isolated part, correlations stay within 2 K at 1 and 2 m/s. If your board has several rows of parts, check [how the air warms between rows](../populated/) before applying that result.
