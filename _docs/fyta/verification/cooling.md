## Through a copper coin

A solid copper insert can carry heat through a board. The result depends on how heat enters the insert. The bonded case sends 10 W through a 10 mm square coin. The press-fit cases test contact at the side wall.

```case
title = "Temperature drop across the heat path"
kind = "Formula"
reference = "Conduction through a bonded insert and two side-wall contact resistances in K·cm²/W."
columns = ["Contact","Exact (K)","FYTA (K)","Error"]
rows = [["Bonded","0.397668","0.397525","-0.036 %"],
  ["Press-fit 0.5","0.796178","0.809064","+1.6 %"],
  ["Press-fit 5","7.96178","8.04711","+1.1 %"]]
plain = "Raising the contact resistance tenfold increases the drop by almost the same factor."
mesh = "30 mm square board, insulated faces and edges. The bonded case uses a conforming mesh."
source = "docs/validation.md"
```

## Across a heatsink base

```case
title = "Spreading resistance"
kind = "Published value"
reference = "Lee's 1998 worked example uses a 25 mm source on a 100 mm plate, 1.3 mm thick."
columns = ["Reading","Published","FYTA"]
rows = [["Source centre","0.66 K/W","0.668 K/W"]]
plain = "The source centre is hotter than its average. FYTA uses the average in the heatsink model."
mesh = "Plate conductivity 200 W/(m·K)."
source = "docs/validation.md"
weak = "The calculation checks the base. Contact quality and airflow between fins still need checking."
```

## How much air does a fan deliver?

Take a fan whose pressure falls in a straight line from 100 Pa at zero flow to zero at 50 m³/h. Suppose the system needs 25 Pa at 25 m³/h and pressure loss grows with the square of flow.

Equate **100 × (1 − Q/50)** and **25 × (Q/25)²**. The positive solution is **30.90 m³/h**, the value checked in [FYTA's fan test](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/tests/test_cooling_extras.py). Using the free-air rating of 50 m³/h would overstate cooling.
