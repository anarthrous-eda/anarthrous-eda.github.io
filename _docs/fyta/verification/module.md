## Match the sensor positions

Eight vertical boards stand 6.35 mm apart. The chassis is open above and below, with insulated covers. Thornton averaged nine sensor readings up the middle of each board, then averaged all eight boards. FYTA models one interior board with a repeating neighbour.

```case
title = "Mean rise above the room"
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
weak = "A clear simulated channel may let more air through than a real slot with leads and obstructions. Check the hottest load on hardware."
chart = "Mean temperature rise in kelvin. The gap grows at the two highest loads."
```

## Why the tutorial gives 55.5 K

The tutorial subtracts 24 °C ambient from a **whole-layer mean** of about 79.5 °C. The study samples **nine positions** and gets 55.7 K above ambient. A resistor's junction is a third reading. Use the same quantity on both sides of a comparison.
