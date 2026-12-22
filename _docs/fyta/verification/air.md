## Natural convection and radiation from a vertical plate

```case
title = "Vertical plate"
kind = "Formula"
reference = "An independent heat balance combines the Churchill–Chu correlation for natural convection with radiative heat loss at 2 W input."
columns = ["Reading","Expected","FYTA"]
rows = [["Rise","10.0715 K","10.0715 K"]]
plain = "Both heat loss terms depend on surface temperature. The predicted temperature rise agrees with the independent solution to the precision shown."
mesh = "100 mm plate, 3 mm copper."
source = "docs/validation.md"
weak = "This comparison verifies convergence for the specified correlation. Its applicability to an enclosed board requires separate validation."
```

## Airflow benchmarks

```case
title = "Nusselt number"
kind = "Published value"
reference = "The Nusselt number expresses the ratio of convective to conductive heat transfer across a fluid layer."
columns = ["Flow","Reference","FYTA"]
rows = [["Square cavity","8.825","8.8252"],
  ["Laminar channel","7.541","7.485"]]
plain = "For the square cavity, FYTA predicts 8.8252 against the de Vahl Davis benchmark of 8.825. For fully developed channel flow, the prediction is 0.7 % below the Shah and London reference."
mesh = "Two-dimensional cavity at a Rayleigh number of 10⁶ and a three-dimensional laminar channel."
source = "docs/validation-report.md"
```

## Forced convection over a wall-mounted cube

```case
title = "Heat transfer by face"
kind = "Published measurement"
reference = "Meinders measured a 15 mm cube with a copper core at 75 °C in a 51 mm channel. The last two columns give signed errors."
columns = ["Face","Measured W/(m²·K)","Laminar","LVEL"]
rows = [["Front","84.1","-8 %","+24 %"],
  ["Back","60.0","-12 %","-9 %"],
  ["Top","55.2","+20 %","+72 %"],
  ["Side","66.8","-6 %","+20 %"],
  ["Whole cube","65.8","-3 %","+24 %"]]
plain = "The laminar model underpredicts the mean heat transfer coefficient by 3 %. Overprediction on the top face partly offsets underprediction on the other faces."
mesh = "Reynolds number 4,440 based on cube height. Meinders, TU Delft, 1998."
source = "docs/validation-report.md"
weak = "The LVEL turbulence model overpredicts the heat transfer coefficient by 72 % on the top face and 24 % over the whole cube."
```
