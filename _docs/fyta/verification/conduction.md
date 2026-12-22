## Through the faces

Heat a 50 mm square uniformly with 1 W. Each face has area 0.0025 m². With heat transfer coefficients of 7 and 4 W/(m²·K), the faces together lose 0.0275 W for every kelvin of rise. Divide 1 W by that figure to get **36.36 K**.

```case
title = "Where does the temperature drop?"
kind = "Formula"
reference = "Uniform heat balance and thermal resistances in series."
columns = ["Difference","Exact","FYTA"]
rows = [["Slab above air","36.3636 K","36.3636 K"],
  ["Top to bottom","6.5625 K","6.5625 K"]]
plain = "In the second check 2 W crosses a 40 mm square through 1.5 mm of material at 0.3 W/(m·K) and 0.2 mm at 0.8 W/(m·K). Multiply the heat flux of 1,250 W/m² by the sum of thickness divided by conductivity."
mesh = "Only the bottom is cooled in the second case."
source = "docs/validation.md"
```

## Along a strip

Hold one end of a 100 × 2 mm strip of 35 µm copper 10 K above ambient. Both faces lose heat at 10 W/(m²·K). The insulated tip still sits 0.435 K above ambient.

```case
title = "Heat entering at the base"
kind = "Formula"
reference = "Insulated-tip fin equation, Incropera and DeWitt, Table 3.4. The exact heat flow is 0.01044 W."
columns = ["Triangle area","FYTA (W)","Error"]
rows = [["0.5 mm²","0.010442","+0.019 %"],
  ["0.1 mm²","0.0104402","+0.002 %"],
  ["0.02 mm²","0.01044","+0.000 %"]]
plain = "The heat approaches the formula as the triangles shrink. At 25 mm the finest mesh gives a rise of 3.85114 K against 3.85113 K."
mesh = "Copper conductivity 390 W/(m·K)."
source = "docs/validation.md"
```

## Around a hole

```case
title = "Heat from a circular hub"
kind = "Formula"
reference = "Annular fin with an insulated outer rim and the inner edge held 10 K above ambient."
columns = ["Reading","Exact (W)","FYTA (W)","Error"]
rows = [["Hub heat","0.358294","0.358671","+0.105 %"]]
plain = "Heat spreads into a wider path as it moves away from the hub. The mesh approximates both circles with straight edges."
mesh = "Radii 5 and 40 mm, maximum triangle area 0.5 mm²."
source = "docs/validation.md"
```
