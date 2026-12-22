## What does the probe measure?

Put 1 W into a patch of radius 2 mm at the centre of a 35 µm copper disc of radius 40 mm. Both faces cool and the rim is insulated.

```case
title = "Centre or average?"
kind = "Formula"
reference = "Radial conduction with convection on both sides, solved using modified Bessel functions."
columns = ["Rise","Exact (K)","FYTA (K)","Error"]
rows = [["Patch mean","37.3475","37.3182","-0.078 %"],
  ["Centre","40.2336","40.2522","+0.046 %"]]
plain = "The centre is almost 3 K hotter than the average. Using the wrong reading matters much more than the numerical error."
mesh = "Both faces at 10 W/(m²·K)."
source = "docs/validation.md"
```

## Through a thick layer

Now heat a 1 mm radius patch on a 1.6 mm thick disc of conductivity 1 W/(m·K). Only the bottom loses heat. The first node represents the middle of the first sheet, so the exact comparison depth changes with the sheet count.

```case
title = "Mean rise at the first sheet"
kind = "Formula"
reference = "Series solution for a disc of radius 20 mm."
columns = ["Sheets / area (mm²)","Exact (K)","FYTA (K)","Error"]
rows = [["1 / 0.05","298.435","312.376","+4.671 %"],
  ["8 / 0.05","399.368","396.063","-0.828 %"],
  ["8 / 0.02","399.368","398.949","-0.105 %"],
  ["16 / 0.02","412.443","411.519","-0.224 %"]]
plain = "Compare the eight-sheet rows to isolate the effect of maximum triangle area."
mesh = "1 W input, insulated sides."
source = "docs/validation.md"
weak = "The one-sheet approximation reads high. Extra sheets alone cannot resolve a tiny source in the plane."
```

## A second solver

```case
title = "One patch on a two-layer board"
kind = "Independent code"
reference = "FYPA uses a square grid. FYTA uses triangles."
columns = ["Rise (K)","FYTA","FYPA 1 mm","FYPA 0.25 mm"]
rows = [["Top peak","34.1415","36.4455","34.1531"],
  ["Top mean","14.2390","14.2390","14.2390"],
  ["Bottom peak","18.2039","18.3022","18.2018"]]
plain = "The mean agrees even on the coarse grid. Refine the grid before relying on the peak."
mesh = "60 mm square board, central 5 mm square patch at 1 W."
source = "docs/validation.md"
```
