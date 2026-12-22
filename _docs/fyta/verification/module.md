## Chassis geometry and sensor locations

The chassis contains eight vertical boards spaced 6.35 mm apart, with insulated covers and openings at the top and bottom. Thornton averaged nine temperature measurements along the vertical centreline of each board, then averaged the results across all eight boards. FYTA models one interior board with a repeating boundary condition.

```case
title = "Mean board temperature rise above ambient"
kind = "Published measurement"
reference = "Thornton's measurements in Beckermann, Smith and Pospichal (1994), Table 3. Power is per resistor."
columns = ["Power","Measured (K)","FYTA (K)","Error"]
rows = [["0.03 W","13.1","13.6","+4 %"],
  ["0.09 W","27.4","25.5","-7 %"],
  ["0.18 W","43.8","38.3","-13 %"],
  ["0.33 W","67.2","55.7","-17 %"]]
plain = "At 0.33 W per resistor the board dissipates 13.2 W. The model underestimates the mean rise by 11.5 K."
mesh = "Solved air, 1 mm grid."
source = "docs/validation-report.md"
weak = "Leads and other obstructions can restrict airflow more than the model assumes. The largest discrepancy occurs at maximum load."
chart = "Measured and predicted mean board temperature rise in kelvin. Underprediction increases at the two highest power levels."
```

## Sensor average and copper-layer average

At 0.33 W per resistor, the [vented module tutorial](../../tutorials/vented-module/) reports a mean front copper temperature of approximately 79.5 °C at 24 °C ambient, a rise of **55.5 K**. The validation study averages the simulated temperatures at the nine sensor positions, giving **55.7 K**. The comparison with measured data uses the nine-position average.
