## Uniform heating and through-thickness conduction

A uniform 1 W heat load is applied to a 50 mm square plate. Each face has an area of 0.0025 m². Heat transfer coefficients of 7 and 4 W/(m²·K) give a combined thermal conductance of 0.0275 W/K and a temperature rise of **36.36 K**.

```case
title = "Plate temperature rise and laminate temperature difference"
kind = "Formula"
reference = "Uniform heat balance and thermal resistances in series."
columns = ["Difference","Exact","FYTA"]
rows = [["Slab above air","36.3636 K","36.3636 K"],
  ["Top to bottom","6.5625 K","6.5625 K"]]
plain = "The two-ply case applies 2 W to a 40 mm square laminate. The plies are 1.5 mm and 0.2 mm thick, with thermal conductivities of 0.3 and 0.8 W/(m·K) respectively. The temperature difference equals the heat flux of 1,250 W/m² multiplied by the sum of the two area-specific thermal resistances."
mesh = "Only the bottom is cooled in the second case."
source = "docs/validation.md"
```

## Straight fin with an insulated tip

The base of a 100 × 2 mm copper strip, 35 µm thick, is held 10 K above ambient. Both faces have a heat transfer coefficient of 10 W/(m²·K). The temperature rise at the insulated tip is 0.435 K.

```case
title = "Base heat flow and mesh convergence"
kind = "Formula"
reference = "Insulated-tip fin equation, Incropera and DeWitt, Table 3.4. The exact heat flow is 0.01044 W."
columns = ["Triangle area","FYTA (W)","Error"]
rows = [["0.5 mm²","0.010442","+0.019 %"],
  ["0.1 mm²","0.0104402","+0.002 %"],
  ["0.02 mm²","0.01044","+0.000 %"]]
plain = "Mesh refinement reduces the error in base heat flow. At 25 mm from the base, the finest mesh predicts a temperature rise of 3.85114 K compared with the analytical value of 3.85113 K."
mesh = "Copper conductivity 390 W/(m·K)."
source = "docs/validation.md"
```

## Annular fin with an insulated rim

```case
title = "Radial heat flow at the hub"
kind = "Formula"
reference = "Annular fin with an insulated outer rim and the inner edge held 10 K above ambient."
columns = ["Reading","Exact (W)","FYTA (W)","Error"]
rows = [["Hub heat","0.358294","0.358671","+0.105 %"]]
plain = "The available conduction area increases with radius. The finite-element mesh represents the inner and outer circular boundaries with straight segments."
mesh = "Radii 5 and 40 mm, maximum triangle area 0.5 mm²."
source = "docs/validation.md"
```
