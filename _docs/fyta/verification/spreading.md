## Circular heat source on a thin copper plate

A circular source of radius 2 mm dissipates 1 W at the centre of a copper disc of radius 40 mm and thickness 35 µm. Both faces transfer heat by convection. The outer rim is insulated.

```case
title = "Centre and area-averaged temperature rise"
kind = "Formula"
reference = "Radial conduction with convection on both sides, solved using modified Bessel functions."
columns = ["Rise","Exact (K)","FYTA (K)","Error"]
rows = [["Patch mean","37.3475","37.3182","-0.078 %"],
  ["Centre","40.2336","40.2522","+0.046 %"]]
plain = "The predicted temperature at the centre exceeds the area average by 2.93 K. This difference exceeds the numerical error in either result."
mesh = "Both faces at 10 W/(m²·K)."
source = "docs/validation.md"
```

## Through-thickness resolution in a thick substrate

A source of radius 1 mm heats the upper surface of a 1.6 mm thick disc with thermal conductivity 1 W/(m·K). Heat leaves through the lower surface only. FYTA places the first temperature node at the mid-plane of the first sheet. The analytical reference therefore depends on the number of sheets.

```case
title = "Mean rise at the first sheet"
kind = "Formula"
reference = "Series solution for a disc of radius 20 mm."
columns = ["Sheets / area (mm²)","Exact (K)","FYTA (K)","Error"]
rows = [["1 / 0.05","298.435","312.376","+4.671 %"],
  ["8 / 0.05","399.368","396.063","-0.828 %"],
  ["8 / 0.02","399.368","398.949","-0.105 %"],
  ["16 / 0.02","412.443","411.519","-0.224 %"]]
plain = "With eight sheets, reducing the maximum triangle area from 0.05 to 0.02 mm² reduces the magnitude of the error from 0.828 % to 0.105 %."
mesh = "1 W input, insulated sides."
source = "docs/validation.md"
weak = "A single sheet overpredicts the temperature rise by 4.671 %. Resolving a small heat source also requires sufficient in-plane mesh density."
```

## Comparison with the FYPA finite-difference solver

```case
title = "Localised heating on a two-layer board"
kind = "Independent code"
reference = "FYPA uses a square finite-difference grid. FYTA uses a triangular finite-element mesh."
columns = ["Rise (K)","FYTA","FYPA 1 mm","FYPA 0.25 mm"]
rows = [["Top peak","34.1415","36.4455","34.1531"],
  ["Top mean","14.2390","14.2390","14.2390"],
  ["Bottom peak","18.2039","18.3022","18.2018"]]
plain = "The mean temperature rise agrees at both grid spacings. Reducing the FYPA grid spacing from 1 mm to 0.25 mm reduces the difference in peak temperature rise on the top surface from 2.30 K to 0.012 K."
mesh = "60 mm square board, central 5 mm square patch at 1 W."
source = "docs/validation.md"
```
