## Does the plate shed its two watts?

```case
title = "Vertical plate"
kind = "Formula"
reference = "Churchill–Chu natural convection plus radiation, balanced independently against 2 W."
columns = ["Reading","Expected","FYTA"]
rows = [["Rise","10.0715 K","10.0715 K"]]
plain = "As the plate warms, both heat loss rates change. Agreement checks that the iteration settles at the right temperature for these equations."
mesh = "100 mm plate, 3 mm copper."
source = "docs/validation.md"
weak = "This cannot establish how well the correlation describes air inside a case."
```

## Can the air solver reproduce a known flow?

```case
title = "Nusselt number"
kind = "Published value"
reference = "Nusselt number compares heat transfer with conduction through still fluid. Higher values mean more heat transfer."
columns = ["Flow","Reference","FYTA"]
rows = [["Square cavity","8.825","8.8252"],
  ["Laminar channel","7.541","7.485"]]
plain = "The buoyancy-driven cavity agrees closely with de Vahl Davis. The developed channel reads about 0.7 % below Shah and London."
mesh = "Cavity Rayleigh number 10⁶ and a separate 3D channel."
source = "docs/validation-report.md"
```

## What happens over a raised part?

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
plain = "The laminar model comes closest overall. Errors on individual faces partly cancel."
mesh = "Reynolds number 4,440 based on cube height. Meinders, TU Delft, 1998."
source = "docs/validation-report.md"
weak = "The LVEL turbulence model overestimates cooling on top by 72 %. A good whole-part result can hide a poor local one."
```
